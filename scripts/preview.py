"""Browse the diary and its research chapters at http://127.0.0.1:8765/."""

from collections import Counter
from functools import lru_cache
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import re
import subprocess
from urllib.parse import quote, unquote, urlsplit

try:
    from docutils.utils.math.latex2mathml import tex2mathml
    from markdown_it import MarkdownIt
except ImportError as exc:
    raise SystemExit('Install preview dependencies with python3 -m pip install markdown-it-py docutils') from exc

ROOT = Path(__file__).resolve().parents[1]
DIARY = '/edition/diary.html'
PUBLISHED_DIARY = 'https://sergei-shteiner.github.io/a-device-for-turning-coffee' + DIARY
HTML_TYPE = 'text/html; charset=utf-8'
NAV_ITEMS = (
    (DIARY + '#ru/day-01', 'Diary', 'Дневник'),
    ('/README.md', 'Project', 'О проекте'),
    ('/research/diary-index.md', 'By day', 'По дням'),
    ('/research/questions.md', 'All questions', 'Все вопросы'),
    ('/topics/', 'Topics', 'Темы'),
    ('/files/', 'Files', 'Файлы'),
)

NAV_CSS = '''
.coffee-nav{margin:0;background:#f8f6f1;border-bottom:1px solid #d6cec2;color:#39322d;font:13px/1.45 system-ui,sans-serif}
.coffee-nav>div{max-width:1120px;padding:8px 20px;margin:auto;display:flex;align-items:center;gap:6px 21px;flex-wrap:wrap}
.coffee-nav a{color:#59483a;text-decoration:none}.coffee-nav a:hover,.coffee-nav a:focus-visible{text-decoration:underline}
.coffee-nav a[aria-current=page]{font-weight:650;color:#214e58}
:lang(en) .preview-ru,:lang(ru) .preview-en{display:none}
@media(max-width:600px){.coffee-nav>div{gap:4px 13px;padding:6px 10px}}
@media print{.coffee-nav{display:none}}
'''
CHAPTER_CSS = '''
*{box-sizing:border-box}html{scroll-padding-top:14px}body{margin:0;color:#29241f;background:#f2eee7;font:17px/1.65 Georgia,'Times New Roman',serif}
main{width:min(920px,100%);margin:26px auto 50px;padding:clamp(20px,5vw,58px);background:#fffdfa;border:1px solid #dfd6c9;border-radius:4px;overflow-wrap:break-word}
main img{display:block;max-width:100%;max-height:72vh;width:auto;height:auto;margin-inline:auto}
h1,h2,h3{line-height:1.2;color:#382920}h1{font-size:clamp(28px,5vw,42px);margin-top:0}h2{margin-top:1.65em;font-size:27px}h3{margin-top:1.5em;font-size:21px}
a{color:#23586a;text-underline-offset:.16em}pre{overflow:auto;background:#f5f1eb;padding:15px;line-height:1.5}
code{font:.85em ui-monospace,Menlo,monospace}blockquote{margin-left:0;padding-left:1em;border-left:3px solid #c8d6d3;color:#4e5652}
table{width:100%;border-collapse:collapse;font:15px/1.55 system-ui,sans-serif}td,th{border-bottom:1px solid #ded7ce;padding:9px;text-align:left;vertical-align:top}th{background:#f4efe7}
math[display=block]{max-width:100%;overflow-x:auto;padding:.45em 0}main :target{scroll-margin:20px}
.folders{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:10px 24px;list-style:none;padding:0}
.folders a{display:block;padding:10px 0;border-bottom:1px solid #ded7ce}main li{margin:.25em 0}.file-list{font:15px/1.7 ui-monospace,Menlo,monospace}
'''
LAST_ENTRY = r'''<script>
(() => {
  const link = document.querySelector('[data-last-diary]');
  const route = /^#(ru|en)\/day-\d{2}(\/\d{2}\.\d{2})?$/;
  try {
    if (location.pathname === '/edition/diary.html') {
      const save = () => {
        if (route.test(location.hash)) {
          sessionStorage.setItem('coffee:last', location.hash);
          link.href = location.pathname + location.hash;
        }
      };
      save();
      document.addEventListener('click', () => queueMicrotask(save));
      window.addEventListener('hashchange', save);
      window.addEventListener('pagehide', save);
    } else {
      const last = sessionStorage.getItem('coffee:last');
      if (route.test(last)) link.href = '/edition/diary.html' + last;
    }
  } catch { /* The navigation also works with session storage disabled. */ }
})();
</script>'''

# Parse math through Markdown rules so code, link destinations and raw HTML stay literal.
INLINE_MATH = re.compile(r'\$(?![\s$])((?:\\.|[^$\n\\])+?)(?<!\s)\$(?!\w)')


def inline_math(state, silent):
    match = INLINE_MATH.match(state.src, state.pos, state.posMax)
    if not match:
        return False
    if not silent:
        token = state.push('math_inline', 'math', 0)
        token.content = match[1]
    state.pos = match.end()
    return True


def block_math(state, start, end, silent):
    def line(number):
        return state.src[state.bMarks[number] + state.tShift[number]:state.eMarks[number]].strip()

    opening = line(start)
    if state.is_code_block(start) or not opening.startswith('$$'):
        return False
    number = start
    lines = [opening[2:]]
    while not lines[-1].endswith('$$'):
        number += 1
        if number == end:
            return False
        lines.append(line(number))
    if not silent:
        lines[-1] = lines[-1][:-2]
        token = state.push('math_block', 'math', 0)
        token.content = '\n'.join(lines).strip()
        token.map = [start, number + 1]
        state.line = number + 1
    return True


@lru_cache(maxsize=2048)
def math_html(formula, display):
    # Translate the few amsmath commands in the chapters that Docutils does not support.
    tex = re.sub(r'\\tag\{([^{}]*)\}', r'\\qquad (\1)', formula)
    tex = re.sub(r'\\rm\s+([A-Za-z]+)', r'\\mathrm{\1}', tex)
    tex = re.sub(r'\\big(?![A-Za-z])', '', tex)
    tex = re.sub(r'\\dots(?![A-Za-z])', r'\\ldots', tex)
    tex = re.sub(r'\\substack\{((?:[^{}]|\{[^{}]*\})*)\}',
                 lambda m: r'\begin{matrix}' + m[1] + r'\end{matrix}', tex)
    try:
        return tex2mathml(tex, as_block=display)
    except (ValueError, KeyError, IndexError, NotImplementedError, SyntaxError):
        return '<code>' + escape(formula) + '</code>'


def math_rule(renderer, tokens, index, options, env):
    token = tokens[index]
    display = token.type == 'math_block'
    return math_html(token.content, display) + ('\n' if display else '')


def preview_link(renderer, tokens, index, options, env):
    token = tokens[index]
    url, marker, fragment = token.attrGet('href').partition('#')
    if url == PUBLISHED_DIARY:
        token.attrSet('href', DIARY + marker + fragment)
    return renderer.renderToken(tokens, index, options, env)


MARKDOWN = MarkdownIt('commonmark', {'html': False}).enable(['table', 'strikethrough'])
MARKDOWN.inline.ruler.before('text', 'math_inline', inline_math)
MARKDOWN.block.ruler.before('fence', 'math_block', block_math, {'alt': ['paragraph']})
MARKDOWN.add_render_rule('math_inline', math_rule)
MARKDOWN.add_render_rule('math_block', math_rule)
MARKDOWN.add_render_rule('link_open', preview_link)


def render_markdown(source):
    tokens = MARKDOWN.parse(source)
    seen = Counter()
    for i, token in enumerate(tokens):
        if token.type == 'heading_open':
            slug = re.sub(r'[^\w -]', '', tokens[i + 1].content.lower()).replace(' ', '-')
            suffix = seen[slug]
            token.attrSet('id', f'{slug}-{suffix}' if suffix else slug)
            seen[slug] += 1
    return MARKDOWN.renderer.render(tokens, MARKDOWN.options, {})


def navigation(active):
    links = []
    for href, en, ru in NAV_ITEMS:
        current = ' aria-current="page"' if href.partition('#')[0] == active else ''
        saved = ' data-last-diary' if href.startswith(DIARY) else ''
        links.append(f'<a href="{href}"{current}{saved}><span class="preview-en">{en}</span>'
                     f'<span class="preview-ru">{ru}</span></a>')
    return '<nav class="coffee-nav" aria-label="Project navigation"><div>' + ''.join(links) + '</div></nav>'


def document(title, body, active):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{escape(title)} · A Device for Turning Coffee</title>'
            f'<style>{NAV_CSS}{CHAPTER_CSS}</style></head><body>{navigation(active)}'
            f'<main>{body}</main>{LAST_ENTRY}</body></html>').encode()


def tracked_files():
    names = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT)
    files = {}
    for raw in filter(None, names.split(b'\0')):
        name = raw.decode('utf-8')
        path = ROOT / name
        if path.is_file() and path.resolve() == path:
            files[name] = path
    return files


def file_page(name, path):
    raw = path.read_bytes()
    if path.suffix.lower() in ('.jpg', '.jpeg'):
        return raw, 'image/jpeg'
    if '/' + name == DIARY:
        source = raw.decode().replace('</head>', f'<style>{NAV_CSS}</style></head>', 1)
        source = source.replace('<body>', '<body>' + navigation(DIARY), 1)
        return source.replace('</body>', LAST_ENTRY + '</body>', 1).encode(), HTML_TYPE
    try:
        source = raw.decode('utf-8')
    except UnicodeDecodeError:
        return raw, 'application/octet-stream'
    if path.suffix == '.md':
        title = source.partition('\n')[0].lstrip('# ')
        body = render_markdown(source)
    else:
        title = path.name
        body = f'<h1>{escape(title)}</h1><pre><code>{escape(source)}</code></pre>'
    return document(title, body, '/' + name), HTML_TYPE


def listing(name, files, dirs):
    if name == 'topics':
        links = []
        for path in sorted(files):
            if re.fullmatch(r'topics/[^/]+/README\.md', path):
                with files[path].open(encoding='utf-8') as source:
                    title = source.readline().strip().lstrip('# ')
                links.append(f'<li><a href="/{quote(path)}">{escape(title)}</a></li>')
        title, style, active = 'Research topics', 'folders', '/topics/'
    else:
        prefix = name + '/' if name else ''
        children = {f[len(prefix):].split('/')[0] for f in files if f.startswith(prefix)}
        links = []
        for child in sorted(children, key=lambda x: (prefix + x not in dirs, x.lower())):
            suffix = '/' if prefix + child in dirs else ''
            links.append(f'<li><a href="/{quote(prefix + child)}{suffix}">{escape(child)}{suffix}</a></li>')
        title, style, active = name or 'Repository files', 'file-list', '/files/'
    body = f'<h1>{escape(title)}</h1><ul class="{style}">' + ''.join(links) + '</ul>'
    return document(title, body, active)


class Preview(BaseHTTPRequestHandler):
    def do_GET(self):
        self.serve(send_body=True)

    def do_HEAD(self):
        self.serve(send_body=False)

    def redirect(self, target):
        self.send_response(302)
        self.send_header('Location', target)
        self.end_headers()

    def serve(self, send_body):
        host = self.headers.get('Host', '')
        if host not in ('localhost:8765', '127.0.0.1:8765', 'localhost', '127.0.0.1'):
            return self.send_error(403)
        name = unquote(urlsplit(self.path).path).strip('/')
        if not name:
            return self.redirect(DIARY + '#ru/day-01')
        files = tracked_files()
        dirs = {str(parent) for path in files for parent in Path(path).parents}
        try:
            if name in files:
                content, mime = file_page(name, files[name])
            elif name == 'files' or name in dirs:
                if name not in ('files', 'topics') and name + '/README.md' in files:
                    return self.redirect('/' + quote(name) + '/README.md')
                content = listing('' if name == 'files' else name, files, dirs)
                mime = HTML_TYPE
            else:
                return self.send_error(404)
        except FileNotFoundError:  # A working-tree file can disappear during a request.
            return self.send_error(404)
        self.send_response(200)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(content)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.end_headers()
        if send_body:
            try:
                self.wfile.write(content)
            except (BrokenPipeError, ConnectionResetError):
                pass


if __name__ == '__main__':
    with ThreadingHTTPServer(('127.0.0.1', 8765), Preview) as server:
        print('http://127.0.0.1:8765/', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

"""Check the self-contained bilingual reader and all local reading routes."""
import base64
import hashlib
import re
import unicodedata
from collections import defaultdict
from functools import lru_cache
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from build import PUBLIC_READER, load_reader, question_markdown

ROOT = Path(__file__).resolve().parents[1]
EDITION = ROOT / 'edition'
READER = EDITION / 'diary.html'
DAYS = range(1, 32)
STATUSES = {'proved', 'refuted', 'computed', 'partial', 'open', 'context'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def filled(value):
    return isinstance(value, str) and value.strip()


def web_address(address):
    parsed = urlsplit(address)
    return parsed.scheme in ('http', 'https') and bool(parsed.netloc)


@lru_cache(maxsize=None)
def anchors(path):
    body = path.read_text()
    names = set(re.findall(r'(?:id|name)="([^"]+)"', body))
    for title in re.findall(r'^#{1,6}\s+(.+)$', body, re.MULTILINE):
        names.add(re.sub(r'[^\w -]', '', title.lower()).replace(' ', '-'))
    return names


def check_target(base, target, routes):
    link = urlsplit(target)
    if link._replace(fragment='').geturl() == PUBLIC_READER:
        path = READER
    elif link.scheme or link.netloc:
        return
    else:
        path = (base / unquote(link.path)).resolve()
    require(path.is_relative_to(ROOT) and path.exists(), f'Missing file: {target}')
    fragment = unquote(link.fragment)
    if path.suffix == '.md' and fragment:
        require(fragment in anchors(path), f'Missing section: {target}')
    if path == READER and fragment:
        require(fragment in routes, f'Missing diary entry or answer: {target}')


class OfflineAssets(HTMLParser):
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        keys = {'script': 'src', 'img': 'src', 'link': 'href', 'source': 'src',
                'iframe': 'src', 'object': 'data', 'video': 'src', 'audio': 'src'}
        address = attrs.get(keys.get(tag))
        if address:
            require(address.startswith('data:'), f'HTML needs an external asset: {address}')


def letters(text):
    return ''.join(ch for ch in unicodedata.normalize('NFKC', text).casefold() if ch.isalnum())


def validate_regions(page, label):
    words = [word[0] for word in page['words']]
    normalized = [letters(word) for word in words]
    sentence = ''.join(normalized)
    positions = [index for index, word in enumerate(normalized) for _ in word]
    expected = defaultdict(set)
    for question in page['items']:
        for cue in [question['cue'], *question.get('more_cues', [])]:
            key = letters(cue)
            start = sentence.find(key)
            require(key and start >= 0 and sentence.find(key, start + 1) == -1,
                    f"{label}: ambiguous or missing cue for {question['id']}: {cue}")
            first, last = positions[start], positions[start + len(key) - 1]
            # A price may end with a separate currency symbol and question mark.
            if (cue.rstrip().endswith('?') and last + 1 < len(words)
                    and not normalized[last + 1] and '?' in words[last + 1]):
                last += 1
            for index in range(first, last + 1):
                expected[index].add(question['id'])

    actual = {}
    previous = -1
    for region in page['regions']:
        first, last = region['first'], region['last']
        ids = region['ids']
        require(previous < first <= last < len(words), f'{label}: overlapping or invalid word ranges')
        require(ids and len(ids) == len(set(ids)), f'{label}: missing or duplicate note at word {first}')
        require(page['words'][first][1] == page['words'][last][1], f'{label}: cue crosses paragraphs')
        check_box(region['box'], page, label)
        for index in range(first, last + 1):
            actual[index] = set(ids)
        previous = last
    require(actual == expected, f'{label}: highlighted words disagree with editorial cues')
    for index, word in enumerate(words):
        if '?' in word:
            require(index in actual, f'{label}: unanswered question mark at {word}')


def check_box(box, page, label):
    left, top, right, bottom = box
    require(0 <= left < right <= page['width'] and 0 <= top < bottom <= page['height'],
            f'{label}: rectangle outside the page: {box}')


def check_page_image(page, label):
    prefix = 'data:image/webp;base64,'
    require(page['image'].startswith(prefix), f'{label}: missing embedded page image')
    raw = base64.b64decode(page['image'][len(prefix):], validate=True)
    require(raw[:4] == b'RIFF' and raw[8:12] == b'WEBP'
            and int.from_bytes(raw[4:8], 'little') + 8 == len(raw),
            f'{label}: invalid or truncated WebP image')
    return hashlib.sha256(raw).digest()


def verify_reader(reader):
    OfflineAssets().feed(READER.read_text())
    require(reader['editions'].keys() == reader['ui'].keys() == {'en', 'ru'}, 'Missing reader language')
    require(reader['github'].startswith('https://github.com/'), 'Invalid GitHub chapter base')
    routes, images = set(), set()
    original_metadata = {}
    for language in ('en', 'ru'):
        pages = reader['editions'][language]
        require(len(pages) == 32, f'{language}: expected a cover and 31 entries')
        ui = reader['ui'][language]
        require(set(ui['status']) == STATUSES and all(filled(v) for v in ui['status'].values()),
                f'{language}: missing status labels')
        seen_ids = set()
        count = marks = 0
        for day, page in enumerate(pages):
            label = f'{language}/day-{day:02d}'
            routes.add(label)
            image = check_page_image(page, label)
            require(image not in images, f'{label}: reuses a different page image')
            images.add(image)
            require(all(filled(page[key]) for key in ('title', 'summary')), f'{label}: missing daily note')
            require(page['words'] and all(len(w) == 2 and filled(w[0]) and filled(w[1])
                                          for w in page['words']), f'{label}: missing transcript')
            require(bool(page['items']) == bool(day), f'{label}: unexpected question count')
            for link in page['links']:
                require(web_address(link['url']), f'{label}: invalid original link')
                check_box(link['box'], page, label)
            if language == 'ru':
                english = reader['editions']['en'][day]
                require([link['url'] for link in page['links']] == [link['url'] for link in english['links']],
                        f'{label}: source links differ from the English edition')
            for item in page['items']:
                key = item['id']
                require(item['day'] == day and re.fullmatch(rf'{day:02d}\.\d{{2}}', key)
                        and key not in seen_ids, f'{label}: invalid question ID: {key}')
                seen_ids.add(key)
                require(all(filled(item[field]) for field in ('q', 'a', 'cue', 'target'))
                        and item['status'] in STATUSES, f'{label}: incomplete answer {key}')
                target = item['target']
                require(not urlsplit(target).scheme and not target.startswith(('/', '//')),
                        f'{label}: use a relative research chapter for {key}')
                if item.get('url'):
                    require(web_address(item['url']), f'{label}: invalid source URL')
                shared = (day, item['status'], target, item.get('url'))
                if language == 'en':
                    original_metadata[key] = shared
                else:
                    require(original_metadata.get(key) == shared, f'{key}: inconsistent bilingual metadata')
                routes.add(f'{label}/{key}')
            validate_regions(page, label)
            count += len(page['items'])
            marks += sum('?' in word[0] for word in page['words'])
        require(seen_ids == original_metadata.keys(), 'The two languages cover different questions')
        print(f'{language}: 32 pages, {count} answers, {marks} printed question-mark tokens verified.')
    for _, _, target, _ in original_metadata.values():
        check_target(ROOT, target, routes)
    return routes


def markdown_targets(text):
    # Link-like TeX coefficients and code examples should not be treated as destinations.
    text = re.sub(r'(?ms)^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?^ {0,3}\1[ \t]*$', '', text)
    text = re.sub(r'(?s)(?<!\\)\$\$.*?(?<!\\)\$\$', 'math', text)
    text = re.sub(r'(`+)[^\n]*?\1', 'code', text)
    text = re.sub(r'(?<!\\)\$(?![\s$])(?:\\.|[^$\n])*?(?<![\s\\])\$(?!\w)', 'math', text)
    return re.findall(r'\[[^\]\n]+\]\(([^)\s]+)\)', text)


def verify_markdown(reader, routes):
    register = ROOT / 'research/questions.md'
    files = [ROOT / 'README.md', EDITION / 'README.md']
    files += list((ROOT / 'topics').rglob('*.md')) + list((ROOT / 'research').glob('*.md'))
    for path in files:
        for target in markdown_targets(path.read_text()):
            check_target(path if target.startswith('#') else path.parent, target, routes)
    expected = {f'day-{day:02d}' for day in DAYS}
    for path in (register, ROOT / 'research/diary-index.md'):
        require(expected <= anchors(path), f'Missing day anchors: {path.name}')
    index = register.read_text()
    rows = [item for page in reader['editions']['en'] for item in page['items']]
    require(index == question_markdown(rows), 'Question titles or chapter links in the index are stale')
    links = markdown_targets(index)
    for day, page in enumerate(reader['editions']['en']):
        for item in page['items']:
            route = f"{PUBLIC_READER}#en/day-{day:02d}/{item['id']}"
            require(links.count(route) == 1, f'Missing or repeated question in index: {route}')
            require('../' + item['target'] in links, f"Question index is missing chapter for {item['id']}")
    print(f'{len(files)} Markdown files and the question index verified.')


if __name__ == '__main__':
    data = load_reader(READER)
    verify_markdown(data, verify_reader(data))

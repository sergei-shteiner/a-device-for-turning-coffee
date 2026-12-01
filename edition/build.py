"""Refresh the Markdown question index from the self-contained bilingual diary."""

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
READER = HERE / 'diary.html'
QUESTION_INDEX = HERE.parent / 'research' / 'questions.md'


def block_span(source, name):
    marker = f'<script type="application/json" id="{name}">'
    start = source.index(marker) + len(marker)
    return start, source.index('</script>', start)


def read_block(source, name):
    start, end = block_span(source, name)
    return json.loads(source[start:end])


def load_reader(path=READER):
    source = path.read_text(encoding='utf-8')
    settings = read_block(source, 'reader-settings')
    notes = read_block(source, 'reader-notes')
    pages = read_block(source, 'reader-pages')
    editions = {}
    for language, printed in pages.items():
        edition = []
        for page, note in zip(printed, notes, strict=True):
            words = [[word, paragraph] for paragraph, text in page['paragraphs'] for word in text]
            items = [
                {**{k: v for k, v in item.items() if k not in ('en', 'ru')},
                 'day': note['day'], **item[language]}
                for item in note['items']
            ]
            edition.append({**page, **note[language], 'items': items, 'words': words})
        editions[language] = edition
    return {**settings, 'editions': editions}


def question_markdown(rows):
    parts = ['# Questions from the diary', '',
             'Each question opens its answer on the page where the artist raised it. '
             'The chapter links open the corresponding research in this repository. '
             'To follow the diary links on your computer, open the repository in a local preview.', '',
             ' · '.join(f'[Day {day}](#day-{day:02d})' for day in range(1, 32)), '']
    current = None
    for row in rows:
        day = row['day']
        if current != day:
            if current is not None:
                parts.append('')
            parts.extend([f'## Day {day:02d}', ''])
            current = day
        title = row['q'].replace('\\', '\\\\').replace('[', '\\[').replace(']', '\\]')
        question = f"[{row['id']} · {title}](../edition/diary.html#en/day-{day:02d}/{row['id']})"
        parts.append(f"- {question} · [Research notes](../{row['target']})")
    return '\n'.join(parts) + '\n'


def save_changed(path, content):
    if path.exists() and path.read_text(encoding='utf-8') == content:
        return
    with TemporaryDirectory(dir=path.parent) as folder:
        staged = Path(folder) / path.name
        staged.write_text(content, encoding='utf-8')
        if path.exists():
            staged.chmod(path.stat().st_mode & 0o777)
        staged.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--github-base', help='Change the GitHub blob URL used by the diary chapter links')
    args = parser.parse_args()
    reader = load_reader()
    rows = [item for entry in reader['editions']['en'] for item in entry['items']]
    if args.github_base:
        source = READER.read_text(encoding='utf-8')
        start, end = block_span(source, 'reader-settings')
        settings = read_block(source, 'reader-settings')
        settings['github'] = args.github_base.rstrip('/')
        encoded = json.dumps(settings, indent=2, ensure_ascii=False).replace('<', r'\u003c')
        save_changed(READER, source[:start] + '\n' + encoded + '\n' + source[end:])
    save_changed(QUESTION_INDEX, question_markdown(rows))


if __name__ == '__main__':
    main()

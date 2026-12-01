# Reading the diary

Open the diary in [English](https://sergei-shteiner.github.io/a-device-for-turning-coffee/edition/diary.html#en/day-01) or [Russian](https://sergei-shteiner.github.io/a-device-for-turning-coffee/edition/diary.html#ru/day-01). Both languages and the replies written one year later are also available in a single [HTML file for offline reading](https://github.com/sergei-shteiner/a-device-for-turning-coffee/raw/refs/heads/main/edition/diary.html). Keeping it inside the repository also gives you access to the linked research chapters and Lean proofs.

Choose a language and a date. **Original page** shows the layout of the 2025 diary in Russian or its anniversary translation in English. **Reading text** lets you resize the type. Hover over an underlined phrase to see the reply, or click or tap to keep it open. With a keyboard, use Tab to reach a phrase, Enter to open it and Escape to close the note. **Notes** collects the full commentary for the day. [Try 12 November in Russian](https://sergei-shteiner.github.io/a-device-for-turning-coffee/edition/diary.html#ru/day-12) · [Read it in English](https://sergei-shteiner.github.io/a-device-for-turning-coffee/edition/diary.html#en/day-12)

You can also browse by date or by question. Each question in the index links to its reply in the diary and to the relevant research chapter. [Day-by-day guide](../research/diary-index.md) · [Question index](../research/questions.md)

## Local preview

The local preview renders the research chapters, their formulas and the date and question indexes alongside the diary. From a Git checkout, install the two Markdown and math rendering libraries in your Python environment and start the server.

```sh
python3 -m pip install markdown-it-py docutils
python3 scripts/preview.py
```

Open the address printed in the terminal. Use **By day** or **All questions** to enter a particular passage. After following a chapter link, **Diary** takes you back to the entry you were reading. Press Ctrl-C in the terminal to stop the server. [Preview script](../scripts/preview.py)

## Editing and checks

To edit a reply, open the HTML in a text editor, find the `reader-notes` block and search for the reply’s identifier. The English and Russian wording sits together under that identifier. For example, `12.01` is the first reply for 12 November. The `reader-pages` block holds the original page images, their transcribed words and the positions of the underlines. [Open reply 12.01](https://sergei-shteiner.github.io/a-device-for-turning-coffee/edition/diary.html#en/day-12/12.01)

After editing the commentary, refresh the Markdown question index and check the edition from the repository root with Python 3.10 or later.

```sh
python3 edition/build.py
python3 edition/check.py
```

When publishing under another repository or branch, use `python3 edition/build.py --github-base https://github.com/OWNER/REPOSITORY/blob/BRANCH` to update the chapter links.

The optional browser check uses Node.js, Playwright and Chromium to exercise the page images, underlines, reading text, keyboard and touch controls offline.

```sh
node edition/browser-check.cjs
```

[About the artwork](../README.md)

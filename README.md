# What hangs in front of me?

1. Unpack the ZIP into a folder of its own. On Windows, right click it and choose Extract All.
2. Open `Paul_and_visitors.pdf`, page 1, and `Logbook.docx`. That is all you need for part 1.

`Texts.xlsx` and `Judge.xlsx` open in Microsoft Excel or in LibreOffice, which is free. If a yellow bar appears, choose Enable Editing.

## For part 4: Python

1. Open a terminal in the folder `check`. On Windows, open the folder, type `cmd` in the address bar and press Enter. On a Mac, open Terminal, type `cd` and a space, drag the folder into the window and press Enter.
2. Type `python3 --version`. We tried 3.11 to 3.14. On Windows, type `py` in place of `python3`, always. Is it missing? Get one of these from https://www.python.org/downloads/ .
3. Type `python3 check.py`. It must say "Ready. 20 pictures, 40 texts."

**Without Python:** open `check.html` in a browser. It has a button for each command.

| Type | What it does |
|---|---|
| `python3 check.py run old` | runs the checks on one version: `old`, `new` or, from part 4 on, `part_4` |
| `python3 check.py show 1` | shows one card and its texts, also those of part 4 |
| `python3 check.py decide` | part 5: which versions may speak by your rule |
| `python3 check.py compare` | part 5: your checks beside the marks of the house |

Change `check.py` with a plain text editor, such as Notepad or Visual Studio Code, and save it before you run it. Leave each file with a part in its name closed until that part. The house and its people are made up.

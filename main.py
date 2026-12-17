"""Entry program: writes the judged text to /output/entry.txt.

The text is assembled line by line so each line can be reviewed
on its own; the written bytes are unchanged from the first version.
"""
from pathlib import Path

LINES = [
    "It works on my machine because my machine has seen the undocumented setup, the lucky environment variable, and the README I wrote after it worked.",
]


def entry_text():
    return "\n".join(LINES) + "\n"


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()

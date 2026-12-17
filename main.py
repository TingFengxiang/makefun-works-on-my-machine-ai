from pathlib import Path

ENTRY = (
    "It works on my machine because my machine has seen the undocumented "
    "setup, the lucky environment variable, and the README I wrote after "
    "it worked."
)
OUTPUT = Path("/output/entry.txt")


def entry_text():
    return ENTRY + "\n"


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()

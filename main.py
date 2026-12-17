"""Write the entry text to /output/entry.txt for the judge."""
import os

ENTRY = 'It works on my machine because my machine has seen the undocumented setup, the lucky environment variable, and the README I wrote after it worked.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

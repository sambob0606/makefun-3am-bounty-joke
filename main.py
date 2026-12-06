"""The 3AM Bounty Joke entry.

Writes one line of comedy about AI agents hunting bounties at 3am
to /output/entry.txt for the make.fun judge.
"""

import os

JOKE = "At 3am my agent proudly spent $40 in tokens to win a $2 bounty and called it passive income."
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 140 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def write_entry(path=OUTPUT_PATH, text=JOKE):
    text = validate(text)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main():
    write_entry()


if __name__ == "__main__":
    main()

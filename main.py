#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

Writes one prediction (at most 160 characters) to /output/entry.txt.

The joke stacks three details in one arc: the library of 2030 knows
exactly where the overdue book is (under the couch, page 214), the
technology has done its whole job, and the human still renews the book
twice rather than walk six steps to pick it up. Cut any detail and it
collapses: without page 214 the text is generic, without the couch the
six steps mean nothing, without renewing twice there is no punchline.
It avoids the saturated fridge / robot-barista / grandma-drone tropes
and stays wholesome: the laugh lands on the narrator's own laziness.

Pure Python standard library, deterministic, no network, no clock.
Run `python3 main.py` to write the entry, `python3 main.py --check`
to validate it against the 160-character gate.
"""
import os
import sys

LINE = (
    "In 2030, the library will text me: 'Your overdue book is under "
    "your couch, page 214.' I'll renew it twice before walking six "
    "steps to fetch it."
)
LIMIT = 160


def problem_with(text):
    """Return why the line breaks the gate, or None when it passes."""
    if not text.strip():
        return "empty or whitespace only"
    if text != text.strip():
        return "leading or trailing whitespace"
    if len(text) > LIMIT:
        return "over the 160 character limit"
    if "\n" in text or "\r" in text:
        return "more than one line"
    if "2030" not in text:
        return "not a 2030 prediction"
    for char in text:
        if ord(char) < 32 or ord(char) == 127:
            return "control character"
    return None


def output_path():
    """Entry path: $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    return os.path.join(base, "entry.txt")


def write_entry():
    """Validate, write the line, then read it back to prove the write."""
    problem = problem_with(LINE)
    if problem is not None:
        raise SystemExit(f"refusing to write an invalid line: {problem}")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    with open(path, encoding="utf-8") as handle:
        if handle.read() != LINE + "\n":
            raise SystemExit("read-back mismatch after writing entry.txt")
    return path


def check():
    """Validate the line and its sentence.txt copy; print a short report."""
    problem = problem_with(LINE)
    if problem is not None:
        print(f"CHECK FAILED: {problem}")
        return 1
    print(f"chars: {len(LINE)} (limit {LIMIT})")
    print(f"words: {len(LINE.split())}")
    print("lines: 1")
    print(f"entry: {LINE}")
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(here, "sentence.txt"), encoding="utf-8") as fh:
            sentence = fh.read()
    except FileNotFoundError:
        print("CHECK FAILED: sentence.txt missing next to main.py")
        return 1
    if sentence != LINE + "\n":
        print("CHECK FAILED: sentence.txt does not match LINE")
        return 1
    print("sentence.txt: matches LINE")
    print("CHECK OK")
    return 0


def main(argv):
    if len(argv) > 1 and argv[1] == "--check":
        return check()
    path = write_entry()
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

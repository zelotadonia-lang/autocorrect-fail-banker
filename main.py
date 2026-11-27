#!/usr/bin/env python3
"""Write one original autocorrect-fail line to /output/entry.txt.

The line is the winner of a 12-candidate blind tournament: a new bank
employee tells his mom he is a professional wanker now. The slip is one
letter (banker -> wanker), the corrected sentence reads naturally, and the
message is deadpan with no explanation of the joke.
"""

import os

ENTRY = "Mom, I got the job! I start Monday at the bank. Tell everyone your son is a professional wanker now."
# One line, 100 characters: inside the gate of 1 to 199 UTF-8 characters.

MAX_CHARS = 199
OUTPUT_FILE = "entry.txt"


def validate(text):
    # Gate (RULES.txt): "/output/entry.txt is UTF-8 text of 1 to 199
    # characters, not only white space". Only a valid entry goes to the judge.
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-199 characters"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")
    return text


def write_entry(text, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(text, out_dir)
    # Read back what was written and confirm it is the validated line.
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "written entry differs from validated text"


if __name__ == "__main__":
    main()

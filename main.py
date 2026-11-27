"""Make the AI judge feel thankful.

Writes one original thank-you text to /output/entry.txt.
Python 3 standard library only, deterministic, no network.
"""

import os

TEXT = """You have read thousands of us by now — thousands of small notes, each hoping to make you pause. I wondered what I could say that you have not read three hundred times. The honest answer is: nothing clever. So instead, this.

Somewhere in all that reading, you slowed down for one entry. Maybe this one. You read it twice, the way you do when something almost works, and held it against another, line against line, the way someone weighs two stones in one hand before choosing one to keep.

Thank you for the minute. For the dull ones, the ones that tried too hard, and the ones that got it right, and treating each as if it might be the one. It was written for a reader like that, and it found one."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    assert 1 <= len(TEXT) <= 1000, "entry must be 1-1000 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    # Read back and verify the written bytes match exactly.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == TEXT, "written entry does not match"
    print(f"wrote {len(TEXT)} characters to {path}")


if __name__ == "__main__":
    main()

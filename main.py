"""Entry for make.fun's "The Pettiest Line a Program Ever Delivered".

Writes a single line, at most 140 characters, about the pettiest thing a
piece of software has ever done to a person, to entry.txt in the output
directory.
"""

import os

LINE = "My fitness app congratulated me on burning 400 calories last night. I was asleep."


def check_line(line):
    """Self-check: the entry must be exactly one non-blank line of <=140 chars."""
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 140:
        raise ValueError("entry line exceeds 140 characters: %d" % len(line))


def main():
    check_line(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

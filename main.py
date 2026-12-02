"""Print the entry's one-line excuse for replying k.

Print-only runner: it reads the line from entry.txt next to this file
and prints it. It never writes any file, so it runs clean in the
grader's read-only sandbox.
"""

from pathlib import Path


def main() -> None:
    # Resolve from this file's location, never from the working directory.
    line = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8").strip()
    print(line)


if __name__ == "__main__":
    main()

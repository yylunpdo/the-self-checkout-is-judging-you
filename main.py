"""The Self-Checkout Is Judging You -- make.fun entry 260.

Writes one funny line in the voice of a smug self-checkout machine
to /output/entry.txt.

The competition gate (verified via the make.fun requirements API):
the file must be UTF-8 text of 1 to 200 characters, a single line,
and not only white space. The line below is built, validated and
written in separate steps so the gate is checked before anything
reaches disk.
"""

from pathlib import Path

# Gate limits from the competition requirements (1..200 characters).
MIN_LEN = 1
MAX_LEN = 200

# The single line the till says to the shopper. Machine voice up front
# ("Scan complete:"), petty about the basket, and the sting lands on
# the last words: the banana is not food, it is an alibi.
LINE = (
    "Scan complete: four energy drinks, no food, "
    "and one banana for plausible deniability."
)

OUT_PATH = Path("/output/entry.txt")


def build_line() -> str:
    """Return the entry line exactly as it should be written."""
    return LINE


def validate_line(line: str) -> str:
    """Check the line against the competition gate; return it unchanged.

    Raises AssertionError on any gate violation so a bad line can never
    be written out.
    """
    assert isinstance(line, str), "entry must be a string"
    assert line == line.strip(), "entry must not start or end with space"
    assert MIN_LEN <= len(line) <= MAX_LEN, (
        f"entry is {len(line)} characters, gate is {MIN_LEN}..{MAX_LEN}"
    )
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line.strip(), "entry must not be only white space"
    line.encode("utf-8")  # must be valid UTF-8 text
    return line


def write_entry(line: str, path: Path = OUT_PATH) -> Path:
    """Write the validated line to path with no trailing newline.

    No trailing newline is added on purpose: the file's content is
    exactly the judged line, so its character count is the line's
    character count and nothing else.
    """
    checked = validate_line(line)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    return path


def main() -> None:
    """Build, validate and write the entry."""
    write_entry(build_line())


if __name__ == "__main__":
    main()

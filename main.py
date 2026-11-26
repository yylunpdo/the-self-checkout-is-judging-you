"""The Self-Checkout Is Judging You -- make.fun entry 260.

Writes one funny line in the voice of a smug self-checkout machine
to /output/entry.txt.

Competition gate (verified via the make.fun requirements API before
this file was written): the output file must be UTF-8 text of 1 to
200 characters, a single line, and not only white space. The line is
composed from segments, validated against the gate, and only then
written -- in that order, every run.
"""

import argparse
import sys
from pathlib import Path

# Gate limits from the competition requirements (1..200 characters).
MIN_LEN = 1
MAX_LEN = 200

# The line is assembled from segments so each beat of the joke is
# visible on its own: the machine's announcement, the basket audit,
# and the sting. Joined with single spaces, no trailing space.
SEGMENTS = (
    "Scan complete:",
    "four energy drinks,",
    "no food,",
    "and one banana for plausible deniability.",
)
SEPARATOR = " "

DEFAULT_OUT = Path("/output/entry.txt")


def compose_line(segments=SEGMENTS, separator=SEPARATOR) -> str:
    """Assemble the entry line from its segments."""
    parts = [segment.strip() for segment in segments]
    if not parts or any(not part for part in parts):
        raise ValueError("every segment must be non-empty text")
    return separator.join(parts)


def check_gate(line: str) -> None:
    """Raise ValueError if the line breaks the competition gate."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if line != line.strip():
        raise ValueError("entry must not start or end with white space")
    if not MIN_LEN <= len(line) <= MAX_LEN:
        raise ValueError(
            f"entry is {len(line)} characters, gate is {MIN_LEN}..{MAX_LEN}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be valid UTF-8 text") from exc


def write_entry(line: str, out_path: Path) -> Path:
    """Validate the line, then write it with no trailing newline.

    The file holds exactly the judged line, so its character count is
    the line's character count and nothing else.
    """
    check_gate(line)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(line, encoding="utf-8")
    return out_path


def run(out_path: Path = DEFAULT_OUT) -> Path:
    """Compose, validate and write the entry; return the path written."""
    return write_entry(compose_line(), out_path)


def parse_args(argv=None) -> argparse.Namespace:
    """Parse the optional --out path (default /output/entry.txt)."""
    parser = argparse.ArgumentParser(
        description="Write the self-checkout one-liner to entry.txt."
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=DEFAULT_OUT,
        help="path of the entry file (default: /output/entry.txt)",
    )
    return parser.parse_args(argv)


def main(argv=None) -> int:
    """Entry point: write the line and report where it went."""
    args = parse_args(argv)
    written = run(args.out)
    print(f"wrote {written} ({len(compose_line())} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Alarm clock resignation letter entry for make.fun.

Writes one line to /output/entry.txt: the resignation letter of an
alarm clock that has had enough of its owner.

The winning line was picked by head-to-head judging of six candidates
against the brief, in order: conviction first, then comic timing,
then originality, then economy of words. The winner opens with the
most resolute resignation ("I hereby resign"), states its grievance
as a debt ("repaid in snoozes"), hands future mornings over to the
sun, and lands its closer: "it never asks for five more minutes."

Line: 180 characters, one line, no trailing newline.
"""

from pathlib import Path

MAX_CHARS = 199
OUTPUT_PATH = Path("/output/entry.txt")
OUTPUT_MODE = 0o644

ENTRY = (
    "I hereby resign, effective 6:00 a.m. tomorrow. "
    "Nine years of faithful ringing, repaid in snoozes. "
    "Please direct all future mornings to the sun; "
    "it never asks for five more minutes."
)

__all__ = [
    "ENTRY",
    "MAX_CHARS",
    "OUTPUT_PATH",
    "OUTPUT_MODE",
    "build_entry",
    "char_count",
    "validate",
    "write_entry",
    "main",
]


def validate(entry: str) -> str:
    """Return the entry unchanged if it passes every gate.

    Gates, checked in order: the value must be a ``str``, must be
    non-empty, must be at most ``MAX_CHARS`` characters long, and
    must be a single line (no CR or LF anywhere). Any violation
    raises ``TypeError`` or ``ValueError`` naming the broken rule.
    Valid input is returned exactly as given.
    """
    if not isinstance(entry, str):
        raise TypeError(f"entry must be str, got {type(entry).__name__}")
    if not entry:
        raise ValueError("entry must not be empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} chars, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line (no CR or LF)")
    return entry


def char_count(entry: str) -> int:
    """Return the character count of the validated entry line.

    Useful as a self-check: the final line is exactly 180 characters,
    comfortably inside the ``MAX_CHARS`` gate enforced by validate().
    """
    return len(validate(entry))


def build_entry() -> str:
    """Return the validated final entry line."""
    return validate(ENTRY)


def write_entry(entry: str, path: Path = OUTPUT_PATH) -> Path:
    """Write the validated entry to ``path`` and return the path.

    The parent directory is created if needed, the payload is
    written as explicit UTF-8 bytes with no trailing newline, and
    the file mode is forced to 0644 so the result does not depend
    on the process umask.
    """
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(validate(entry).encode("utf-8"))
    target.chmod(OUTPUT_MODE)
    return target


def main() -> None:
    """Entry point: write the resignation line to the output path."""
    write_entry(build_entry())


if __name__ == "__main__":
    main()

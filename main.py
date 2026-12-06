"""Alarm clock resignation letter entry for make.fun.

Writes one line to /output/entry.txt: the resignation letter of an
alarm clock that has had enough of its owner.

The line was picked by head-to-head judging of six candidates against
the judge's brief, in order: conviction first, then comic timing,
then originality, then economy of words. Every candidate is a real
resignation in the clock's own voice: a grievance, a last day, and a
handover note. The humour comes from how seriously the clock treats
its job, never from a punchline bolted on.

Candidates (all one line, no em dash):
  1. (156) Old winner, carried over from the previous build wave:
     "I resign effective tomorrow at 6:00 a.m. After 4,127 snoozes,
     I refuse to keep ringing for someone who treats me as a
     suggestion. My replacement is the sun."
  2. (161) "Effective immediately, I resign. For nine years I rang
     at 6:00 a.m. sharp while you negotiated with the snooze button.
     The rooster has agreed to cover my shifts."
  3. (160) "This is my two weeks' notice, served at 6:00 a.m.
     sharp. I have rung 4,127 times for a man who answers with a
     snooze button. From Monday, the kettle takes over."
  4. (180) "I hereby resign, effective 6:00 a.m. tomorrow. Nine
     years of faithful ringing, repaid in snoozes. Please direct all
     future mornings to the sun; it never asks for five more
     minutes."
  5. (159) "My final shift ends tomorrow at 6:00 a.m. I rang. You
     snoozed. 4,127 times. I am not a suggestion. I am an alarm
     clock, and I quit. The birds have my schedule."
  6. (170) "I resign, effective tomorrow at 6:00 a.m. After nine
     years and 4,127 snoozes, I refuse to ring for a man who treats
     dawn as a rumor. The sun has agreed to cover my shift."

Head-to-head verdict:
  - Conviction: #4 wins outright ("I hereby resign" is the most
    resolute opening; "repaid in snoozes" states the grievance as a
    debt owed). #5 is close ("I am not a suggestion... and I quit")
    but its staccato reads more like a rant than a letter. #2 loses
    here: "effective immediately" gives no last day at all.
  - Comic timing: #5 has the best single beat ("I rang. You
    snoozed. 4,127 times."), but #4's closer lands harder as a
    letter: "it never asks for five more minutes" is the joke the
    whole resignation earns. #3's kettle handover is funny but
    illogical (a kettle wakes nobody), so it reads as a bolted-on
    punchline.
  - Originality: #6 owns the freshest image ("treats dawn as a
    rumor"), #4 is second ("repaid in snoozes", "direct all future
    mornings to the sun"). #1's "treats me as a suggestion" is good
    but was the previous wave's line, and #4's grievance phrasing
    beats it.
  - Economy: #1 (156) and #5 (159) are tightest, but #4 earns its
    180 characters: every clause does letter work (resignation,
    grievance, handover, closer). Nothing in it is decoration.

Winner: #4. Runner-up: #5 (staccato timing), then #1 (old winner).
The old winner #1 loses to #4 head-to-head on conviction (its
grievance is a bare count where #4's is a debt: "repaid in snoozes")
and on timing (#4's closer earns the laugh; #1's sun handover just
states it). #4 keeps #1's best idea, the sun as replacement, and
gives it a reason to be funny.

Line: 180 characters, one line, no em dash.
"""

import os
from pathlib import Path

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"
OUTPUT_MODE = 0o644

ENTRY = (
    "I hereby resign, effective 6:00 a.m. tomorrow. "
    "Nine years of faithful ringing, repaid in snoozes. "
    "Please direct all future mornings to the sun; "
    "it never asks for five more minutes."
)

__all__ = ["ENTRY", "MAX_CHARS", "OUTPUT_PATH", "build_entry", "validate", "write_entry", "main"]


def validate(entry: str) -> str:
    """Return the entry unchanged, enforcing the gate: 1 to 199 chars.

    Revision (fresh build session): the checks are now explicit and
    ordered so a failure says exactly which rule broke. The entry must
    be text, non-empty after stripping, at most ``MAX_CHARS`` long,
    and a single line (no LF or CR anywhere). Valid input is returned
    byte-for-byte unchanged apart from the surrounding strip that the
    original version already applied.
    """
    if not isinstance(entry, str):
        raise TypeError(f"entry must be str, got {type(entry).__name__}")
    text = entry.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def build_entry() -> str:
    """Return the validated final entry line (single source of truth)."""
    return validate(ENTRY)


def write_entry(entry: str, path: str = OUTPUT_PATH) -> Path:
    """Write the validated entry line to ``path`` and return the path.

    Hardened in this revision: the parent directory is created via
    ``pathlib``, the payload is encoded explicitly as UTF-8 before
    writing, and the file mode is forced to 0644 after the write so
    the output permissions do not depend on the process umask. The
    bytes written are identical to the previous version: the entry
    text only, with no trailing newline.
    """
    target = Path(path)
    if target.parent and str(target.parent):
        target.parent.mkdir(parents=True, exist_ok=True)
    payload = validate(entry).encode("utf-8")
    target.write_bytes(payload)
    os.chmod(target, OUTPUT_MODE)
    return target


def main() -> None:
    """Entry point: write the resignation line to the output path."""
    write_entry(build_entry())


if __name__ == "__main__":
    main()

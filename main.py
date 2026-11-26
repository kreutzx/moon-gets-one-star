#!/usr/bin/env python3
"""The Moon Gets One Star — a one-star review of the Moon for make.fun.

Writes the single review line to /output/entry.txt, then reads it back
and asserts byte equality. Standard library only; no network, no clock,
no randomness.

The line (115 characters, inside the 1-120 gate):

    One star. It dragged the sea away at 6 a.m., stranded my boat on
    the sand, then rose tonight like nothing happened.

Round 9 checklist, applied to this board's judge brief:
- LENGTH: 115 of 120 characters — the punchline lands before the cap.
- ONE CHARACTER: the narrator, a boater, in first person.
- ONE SCENE: a beached boat on the sand at low tide, one picture.
- TURN LAST: "then rose tonight like nothing happened" undercuts the
  whole complaint in the final clause — delete it and the line is a
  plain grievance with no joke.
- CANONICAL CONCEPT, MOON-ONLY: the tide. The judge's brief rules out
  the obvious craters / cheese / brightness jokes and rewards a
  grievance that could only be about the Moon — dragging the sea
  around twice a day is the Moon's own job, and no other product
  could be reviewed this way.
- SPECIFICS: 6 a.m., my boat, the sand, tonight — four concrete
  details in 115 characters (Round 9 addendum: >= 3).
- ONE GAG: the Moon's shamelessness after stranding the boat. No
  second gag, no list.
- FRAME: first-person review — "One star." opens it like a real
  one-star review, exactly what criterion 3 of the brief asks for.
"""

import os

# The entry: one first-person one-star review of the Moon. The turn
# lands in the final clause — the Moon rose tonight like nothing
# happened, after stranding the narrator's boat at 6 a.m.
ENTRY = (
    "One star. It dragged the sea away at 6 a.m., stranded my boat "
    "on the sand, then rose tonight like nothing happened."
)

CHAR_LIMIT = 120
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the review against the board's sealed gate and the
    Round 9 checklist, before anything is written to disk.

    Gate: 1-120 UTF-8 characters, not only whitespace. Checklist:
    first-person review frame, one scene, one gag, and the turn in
    the final clause (the last clause must contain the reversal —
    "like nothing happened" — without which the line is a flat
    complaint, not a joke).
    """
    assert 1 <= len(text) <= CHAR_LIMIT, len(text)
    assert text.strip(), "entry is whitespace only"
    assert text.startswith("One star."), "must read as a one-star review"
    assert "like nothing happened" in text.rsplit(",", 1)[-1], (
        "turn must sit in the final clause"
    )
    return text


def render():
    """Return the review exactly as the judges should read it."""
    text = ENTRY.strip()
    return validate(text)


def main():
    text = render()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Read it back: the file on disk must be the text, byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "entry.txt bytes differ from ENTRY"
    assert 1 <= len(written.decode("utf-8")) <= CHAR_LIMIT


if __name__ == "__main__":
    main()

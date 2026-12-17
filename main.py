"""Grandma has production access.

The form is checked first - exactly three words before the
parenthesis - so the alert reads like a real pager headline:
Grandma Pushed Deploy. The parenthetical then recontextualizes the
whole incident: this was not sabotage or a Friday release, it was a
wholesome backup that somehow reached prod. The comedy is the gap
between the severity of the alert and the innocence of the reason.

Rejected drafts: an intern finding the big red button (worn out),
a CEO demoing live on prod (good, but familiar), and a cat walking
the keyboard (the oldest outage meme there is).
"""

import os
from pathlib import Path

# Sealed gate: entry.txt must be UTF-8 text of 1 to 140 characters.
GATE_MAX_CHARS = 140

# Exactly three alert words, then the parenthetical that makes it
# funnier instead of explaining it.
ALERT = "Grandma Pushed Deploy (she only wanted the family photos backed up)"


def deliver() -> Path:
    """Write the alert to $MAKEFUN_OUTPUT_DIR/entry.txt and return the path."""
    payload = ALERT + "\n"
    assert "\n" not in ALERT, "entry must stay on one line"
    assert ALERT == ALERT.strip(), "no leading or trailing whitespace"
    assert ALERT.isascii(), "plain ASCII, no smart punctuation"
    assert 1 <= len(payload) <= GATE_MAX_CHARS, (
        f"entry.txt would be {len(payload)} chars, gate is {GATE_MAX_CHARS}"
    )
    head, _, tail = ALERT.partition("(")
    assert len(head.split()) == 3, "exactly three words before the parenthesis"
    assert tail.rstrip().endswith(")"), "parenthetical must close"
    assert len(tail.strip()) > 1, "brief parenthetical reason required"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(payload, encoding="utf-8")
    return target


if __name__ == "__main__":
    written = deliver()
    print(f"Wrote {written} ({len(ALERT) + 1} chars incl. newline, gate {GATE_MAX_CHARS})")

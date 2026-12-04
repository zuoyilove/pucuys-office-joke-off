#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — a make.fun entry.

Writes one original single-sentence joke about office life to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Gate (kit RULES.txt): UTF-8 text, 1-199 characters, not only
whitespace, a single sentence. The judge (z-ai/glm-5.3-flash) weighs,
in order: plainly about office life; a genuine laugh from a setup
that pays off in a surprising turn; an original premise and phrasing,
not a familiar office cliche; clear on one read; every word pulling
toward the laugh, shorter and sharper beating padded. Ranking
tie-breaks favour the smaller text, then the earlier receipt, so the
line is kept as short as the joke allows.
"""

import hashlib
import os
import sys

# The joke, written for this bounty. Setup: HR's emergency-contact
# form, a piece of office paperwork everyone has filled in. Payoff:
# the Wi-Fi password is the one thing that actually saves you every
# workday, so it is, literally, the emergency contact. No printer, no
# meeting, no Monday, no resignation letter — the turn is the mundane
# office lifeline standing in for a person. Original, not copied from
# any house anchor text or from another entry in this bounty.
ENTRY = "HR asked for my emergency contact, so I wrote down the Wi-Fi password."


def main() -> int:
    # Gate self-checks: the sealed scorer refuses anything outside
    # 1-199 characters, so refuse to write a bad file rather than
    # hand one in.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, gate is 1-199"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # Judge brief: one sentence, office life at its centre (HR, the
    # emergency-contact form, the office Wi-Fi); no throat-clearing
    # setup, no explained punchline; no hashtag or stage direction.
    # Kept short on purpose: the ranking tie-break prefers the
    # smaller text.
    assert "\n" not in ENTRY, "must be one line"
    assert "#" not in ENTRY and "[" not in ENTRY, "no hashtag or stage direction"
    assert "HR" in ENTRY and "Wi-Fi password" in ENTRY, "setup and payoff present"
    # Exactly one sentence: a single terminal full stop, no earlier
    # sentence break, no trailing space that would smuggle a second
    # sentence or a blank line past the gate.
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, "must be exactly one sentence"
    assert ENTRY == ENTRY.strip(), "no leading or trailing whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    data = ENTRY.encode("utf-8")
    # Read-back verification: the file the grader reads must be exactly
    # the text the asserts above approved — a write that silently
    # re-encoded or truncated the line would otherwise pass unnoticed.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    assert written == ENTRY, "entry.txt on disk differs from ENTRY"
    print(f"wrote {path}: {len(ENTRY)} chars, {len(data)} bytes, "
          f"md5 {hashlib.md5(data).hexdigest()} (read-back verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

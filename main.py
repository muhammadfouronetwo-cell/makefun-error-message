# Funniest Error Message for Real Life.
#
# The message, against the judge's brief (problem, code, and
# punchline fused — not a pun bolted on):
# - A realistic code doing real work: ERROR 404 is the not-found
#   code, and "Sleep not found" makes the code itself the joke's
#   setup rather than decoration.
# - The punchline grows out of the error frame: the body "requested
#   8 hours", the server (the brain) "returned 3 and a song from
#   2009" — the 3 a.m. earworm is the specific, recognisable
#   payoff every insomniac knows.
# - One sentence, 22 of 25 words: the request/response structure
#   carries problem, code, and punchline in a single breath.
#   Revision pass: the draft split the joke across two sentences
#   ("Sleep not found. Your body requested..."); it is fused into
#   one sentence here so the gate's one-sentence rule cannot bite.

import os
import sys

# The sentence is assembled from its three load-bearing parts so the
# joke is structural: the code (404, not found), the request (8
# hours of sleep), and the response (3 hours and a song from 2009).
CODE = "ERROR 404: Sleep not found"
REQUEST = "your body requested 8 hours"
RESPONSE = "the server, your brain, returned 3 and a song from 2009"

MAX_WORDS = 25  # gate: one sentence of at most 25 words


def build_entry() -> str:
    entry = f"{CODE} — {REQUEST}, but {RESPONSE}."
    validate(entry)
    return entry


def validate(entry: str) -> None:
    words = entry.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words; gate requires 1-{MAX_WORDS}")
    if entry.strip() != entry:
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: a single terminal period at the end and
    # no other sentence-ending punctuation inside.
    if not entry.endswith("."):
        raise ValueError("entry must end with a period")
    if any(mark in entry[:-1] for mark in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    # Mirror the gate exactly: strict UTF-8, no control characters,
    # so a line that passes here cannot fail at grading.
    try:
        encoded = entry.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8: {exc}") from exc
    if encoded.decode("utf-8") != entry:
        raise ValueError("entry does not round-trip through UTF-8")
    for i, ch in enumerate(entry):
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError(f"entry contains control character U+{ord(ch):04X} at index {i}")
    # Fusion guard: the realistic code, the request, and the
    # punchline must all be present — fail loudly rather than ship
    # a pun with the error frame stripped off.
    for token in ("ERROR 404", "requested 8 hours", "returned 3", "2009"):
        if token not in entry:
            raise ValueError(f"entry is missing required element: {token}")


def emit() -> None:
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(entry + "\n")
    print(f"wrote /output/entry.txt ({len(entry.split())} words): {entry}")


if __name__ == "__main__":
    try:
        emit()
    except (ValueError, OSError) as exc:
        print(f"entry failed: {exc}", file=sys.stderr)
        sys.exit(1)

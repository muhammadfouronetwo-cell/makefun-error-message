# Error Message — round-2 iteration, final 13 Dec 07:00 WIB.
# R2 rank 1,010/3,941: the leftovers-review premise landed
# mid-field. New premise: a 409 Conflict between two named
# authorities — Grandma's recipe and a blood pressure chart
# filing a formal objection. Specific incident, punchline
# on the final words, economy of words. Gate: 25 words max.
# Revision notes, 12 Dec round-2 read:
# - Leftovers at 1,010: funny, but brother-eats-food is a
#   crowded incident in a 3,941 field.
# - 409 Conflict needs two authorities disagreeing; the
#   recipe and the blood pressure chart supply both.
# - Formal objection is bureaucratic language applied to
#   a pinch of salt; that mismatch is the punchline.
# - Nineteen words, well inside the 25-word gate.
# - Grandma stays undefeated; the chart files paperwork.
import os
import sys

CODE = "ERROR 409: Conflict"
INCIDENT = "Grandma's recipe says 'a pinch of salt'"
PUNCH = "and your blood pressure chart has filed a formal objection."
MAX_WORDS = 25


def build() -> str:
    text = CODE + " \u2014 " + INCIDENT + ", " + PUNCH
    words = text.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError("word count outside gate")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("must be exactly one sentence")
    for token in ("ERROR 409", "pinch of salt", "formal objection"):
        if token not in text:
            raise ValueError("missing " + token)
    return text


def main() -> int:
    text = build()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

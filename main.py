# Error Message v2 (11 Dec round-1 iteration, rank 1,846/2,962).
# Round-1 lesson: the entry above us won on a specific incident
# (a washing machine adopting a sock), not a generic pun. Our
# sleep-404 premise was generic. New premise: one concrete
# incident - labelled leftovers deleted by a brother who then
# reviews them - with the 410 Gone code doing the setup work.
import os
import sys

CODE = "ERROR 410: Gone"
INCIDENT = "the leftovers you labelled 'DO NOT EAT' were deleted by your brother"
PUNCH = "who left a review: '4 stars, needed salt'."
MAX_WORDS = 25


def build():
    # Code, incident, and punchline must stay fused in one breath.
    text = CODE + " \u2014 " + INCIDENT + ", " + PUNCH
    words = text.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError("word count outside gate")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("must be exactly one sentence")
    for token in ("ERROR 410", "DO NOT EAT", "4 stars"):
        if token not in text:
            raise ValueError("missing " + token)
    return text


def main():
    text = build()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

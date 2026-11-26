"""The Self-Checkout Is Judging You -- round 3 entry.

Three fresh candidate lines, each from a different angle, scored 0-5
against the judge's five criteria, most important first:
  (1) judgmental self-checkout machine voice,
  (2) real laugh on a single read, twist/sting a stranger gets cold,
  (3) smug and petty about the basket / how the shopper bags it,
  (4) tight, no padding, every word earning its place,
  (5) fresh, not a self-checkout joke everyone has heard.

Candidate A -- the machine catches the shopper hiding junk food:
  "You scanned the kale first, like that cancels the four frozen
  pizzas underneath. It does not. I counted."
  Scores: voice 5, laugh 4, petty 5, tight 4, fresh 3 = 21.
  The "I counted" sting is strong and petty, but kale-on-top-of-pizza
  is a familiar healthy-cover gag, so it loses on freshness.

Candidate B -- the machine reads one strange pairing:
  "One potato, one bottle of champagne. One of you is celebrating
  tonight. The other is dinner. I know which."
  Scores: voice 4, laugh 5, petty 4, tight 5, fresh 5 = 23.
  The twist lands cold with no setup: two lonely items, one is the
  celebration and one is the meal, and the machine knows which is
  which. Short, specific, and not a joke the till has told before.

Candidate C -- the machine counts the shopper's own-bag hypocrisy:
  "You brought your own bag, then took six of mine. The planet
  thanks you. I am keeping count."
  Scores: voice 5, laugh 4, petty 5, tight 5, fresh 3 = 22.
  Very much the machine's voice and very petty about bagging, but
  reusable-bag virtue signalling is a well-worn target.

WINNER: Candidate B, highest total (23). Its laugh comes from the
pairing itself rather than from a setup, the sting ("I know which")
is the machine talking down to the shopper, and nothing in it is a
recycled self-checkout cliche.
"""

import os

# The three candidates, with per-criterion scores in judge order:
# (voice, laugh, petty, tight, fresh).
CANDIDATES = [
    {
        "text": (
            "You scanned the kale first, like that cancels the four "
            "frozen pizzas underneath. It does not. I counted."
        ),
        "scores": (5, 4, 5, 4, 3),
    },
    {
        "text": (
            "One potato, one bottle of champagne. One of you is "
            "celebrating tonight. The other is dinner. I know which."
        ),
        "scores": (4, 5, 4, 5, 5),
    },
    {
        "text": (
            "You brought your own bag, then took six of mine. The "
            "planet thanks you. I am keeping count."
        ),
        "scores": (5, 4, 5, 5, 3),
    },
]


def pick_winner(candidates):
    """Return the candidate with the highest total score (first on ties)."""
    best = None
    best_total = -1
    for candidate in candidates:
        total = sum(candidate["scores"])
        if total > best_total:
            best = candidate
            best_total = total
    return best


def validate(text):
    """Gate: 1-200 chars, one line, no double spaces or tabs, no edge whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line with no tabs")
    if "  " in text:
        raise ValueError("entry contains a double space")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main():
    winner = pick_winner(CANDIDATES)
    text = winner["text"]
    validate(text)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

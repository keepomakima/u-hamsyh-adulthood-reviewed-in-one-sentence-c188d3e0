"""make.fun entry: Adulthood, Reviewed in One Sentence.

Writes one plain-text sentence, a one-star product review of being an
adult, to /output/entry.txt. Stdlib-only (os, sys); no network;
deterministic: the same bytes on every run.

Design (from the published judge brief, criteria in order):
1. One sentence, review voice: "Adulthood gets one star because ..."
   -- a product review of being an adult, funny and painfully honest,
   not a slogan, rant, or motivational quote.
2. Real joke from a recognizable adult truth: Sunday evening is the
   loading screen for Monday, and the ad can never be skipped -- the
   Sunday dread everyone knows, reframed, not a bolted-on pun.
3. One specific adult experience, named precisely: Sunday evening,
   the brief's own example, pinned down to a single moment.
4. Store-review voice kept throughout: the star rating plus the
   buyer's complaint energy, no drift into a diary line.
5. As few words as possible: 21 words, 115 characters -- sharp and
   quotable, every word earning its place.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to
160 characters, not only whitespace. The brief caps the sentence at
25 words, so the program enforces that too, plus exactly one
sentence (a single terminal period).
"""

import os
import sys

LINE = "Adulthood gets one star because Sunday evening is just the loading screen for Monday and you can never skip the ad."

MAX_CHARS = 160
MAX_WORDS = 25

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def validate_entry(line: str) -> str | None:
    if not (1 <= len(line) <= MAX_CHARS):
        return "entry length %d outside 1-%d" % (len(line), MAX_CHARS)
    if not line.strip():
        return "entry is only whitespace"
    if len(line.split()) > MAX_WORDS:
        return "entry has %d words, over %d" % (len(line.split()), MAX_WORDS)
    if line.count(".") != 1 or not line.endswith("."):
        return "entry must be exactly one sentence"
    return None


def write_entry(path: str, text: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> int:
    error = validate_entry(LINE)
    if error is not None:
        sys.stderr.write(error + "\n")
        return 1
    write_entry(os.path.join(OUTPUT_DIR, ENTRY_FILENAME), LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

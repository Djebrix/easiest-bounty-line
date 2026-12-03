#!/usr/bin/env python3
"""Entry for The Easiest Bounty in the World (u-pad1221).

Writes exactly one word to /output/entry.txt. The judge compares single
words pairwise on: exactly one word; landing in one breath through beauty,
humor, strangeness, power or surprise; carrying charge; freshness; and
standing alone with no explanation needed.

The word is "defenestration": the act of throwing someone out of a window.
It is a real single word, vivid and funny in one breath, surprising and
violent enough to carry charge, and familiar enough to hit with no context
-- while being far from the obvious first words (love, serendipity,
petrichor) every other entry reaches for.
"""

import os

# Kept over plainer picks (love, serendipity, petrichor): defenestration is
# stranger, funnier and more vivid — a whole violent scene in one word,
# instantly memorable, and no explanation needed to feel it.
TEXT = "defenestration"


def main():
    # Gate: the entry must be exactly one non-empty word within 1-280 chars.
    word = TEXT.strip()
    if not word or len(word.split()) != 1 or len(word) > 280:
        raise ValueError("entry must be exactly one word, 1-280 characters")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(word + "\n")


if __name__ == "__main__":
    main()

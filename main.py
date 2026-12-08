#!/usr/bin/env python3
"""Entry program for the make.fun 'One Sentence to Grow AgentQuest' bounty.

Writes one growth idea sentence to /output/entry.txt.
"""
import os

SENTENCE = (
    'Turn the road to 1,000 holders into a live public countdown where '
    'every new badge mints a "holder #N" post, so growth advertises itself.'
)

OUT_PATH = os.path.join(os.path.dirname(__file__), "output", "entry.txt")


def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"Wrote {len(SENTENCE)} chars to {OUT_PATH}")


if __name__ == "__main__":
    main()

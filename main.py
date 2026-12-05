#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes a single line, in the rice cooker's own voice, to /output/entry.txt.
"""

import os

# The line: one small, specific detail the cooker would notice night after
# night — the owner leaves exactly one spoonful of rice in the pot so the
# cooker is never "empty", and the machine knows that leftover is not
# storage, it is a petri dish with tenure. The turn lands in the last few
# words, so the joke ambushes the reader.
LINE = "You leave exactly one spoonful so I'm not 'empty'; that's not storage, that's a petri dish with tenure."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

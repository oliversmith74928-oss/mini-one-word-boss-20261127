"""One Word for the Boss — entry program.

Writes a single word describing the boss to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only.
"""

import os

WORD = "quick-question"
# The word: every boss's "quick question" is never quick — it eats an hour,
# spawns three follow-ups, and ends with a meeting about the meeting.
# One hyphenated word, instantly true, no explanation needed.


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()

"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction to entry.txt.

Gate (from RULES.txt): the output file must be UTF-8 text of 1 to 200
characters, not only whitespace. The entry names a specific end-of-the-world
day and a short funny reason, in one tight line.
"""

import os

# The prediction: Pi Day fits the joke — the universe runs out of digits.
ENTRY = (
    "March 14, 2027: the world ends on Pi Day, when the universe "
    "runs out of digits and rounds itself down to zero."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert "2027" in text, "entry must name a specific year"
    assert ":" in text, "entry must separate the day from its reason"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

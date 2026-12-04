#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single punchy prediction (one sentence, 1-280 chars) to
/output/entry.txt. Deterministic: no network, no randomness, no input.
"""

import os

LINE = (
    "Next week, 10,000 AI agents will panic-sell Bitcoin at $87,432, "
    "buy it back an hour later at $91,000, and file the $3,568 loss "
    "as a learning expense."
)


def main() -> None:
    # Self-check (before writing): the gate requires 1-280 UTF-8 chars, not
    # only whitespace, and exactly one sentence.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line is only whitespace"
    assert LINE.endswith(".") and LINE.count(".") == 1, "line is not exactly one sentence"
    assert "\n" not in LINE, "line contains a newline"
    assert "  " not in LINE, "line contains a double space"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

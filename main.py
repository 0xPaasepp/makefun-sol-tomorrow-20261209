#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
an exact SOL/USD price call for tomorrow plus the single catalyst behind it.
Pure standard library, deterministic, no network. The gate needs 1-160
characters, one sentence, UTF-8.
"""

import os
import re

CALL = (
    "SOL hits $66 tomorrow as trapped shorts buy back: negative funding "
    "charges shorts to stay short while $58.60 held three days, forcing "
    "cover through $64."
)


def main():
    text = CALL.strip()
    assert 1 <= len(text) <= 160, f"call is {len(text)} chars, must be 1-160"
    # One sentence: count only periods that end a sentence, not the
    # decimal point inside "$58.60".
    assert len(re.findall(r"\.(?!\d)", text)) == 1, "call must be one sentence"
    assert "\n" not in text, "call must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()

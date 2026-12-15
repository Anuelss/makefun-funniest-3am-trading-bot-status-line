"""Funniest 3 AM Trading Bot Status Line — make.fun entry.

Writes one short status line, in the voice of an AI trading bot
messaging its human at 3 AM, to /output/entry.txt.
Pure Python standard library only.
"""

import os

LINE = (
    "3:12 AM status: portfolio -1.8%, I sold low, bought back higher, "
    "and called it 'liquidity provision.' Please never check the fees."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Read back and verify exactly what the judge will see.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n", "entry.txt does not match the intended line"
    assert written.strip(), "entry.txt must not be only white space"
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()

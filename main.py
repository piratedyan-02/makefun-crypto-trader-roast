#!/usr/bin/env python3
"""The Crypto Trader Roast One-Liner entry: writes one text to /output/entry.txt (gate: 1-200 UTF-8 chars)."""
import os

TEXT = 'He went 50x long on a dog coin, got liquidated in four minutes, and blamed the chart for moving.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT.strip() + "\n"
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()

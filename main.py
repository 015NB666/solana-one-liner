#!/usr/bin/env python3
"""Writes one original funny line to /output/entry.txt. Stdlib only,
deterministic, no network access. The line is embedded below."""
import os

LINE = 'Solana went down for maintenance again, so my wallet and I are just standing here refreshing, pretending this is a feature called patience.'

def main():
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 chars"
    assert "\n" not in LINE.strip(), "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE.strip())

if __name__ == "__main__":
    main()

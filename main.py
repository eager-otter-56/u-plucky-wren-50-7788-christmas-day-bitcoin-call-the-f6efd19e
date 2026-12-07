#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes one English Bitcoin outlook ending with a Christmas Day 2026
price call to /output/entry.txt. Deterministic, no network, no secrets.
"""
import os

ENTRY = (
    "Bitcoin trades $47,000 on Dec 7, rebounding 6% from the weekend low "
    "of $40,953. The flush was driven by $3.79B in liquidations following "
    "the AI-encryption scare, but sustained by heavy outflows: $1.8B left "
    "spot ETFs by Dec 4, including $1.54B from BlackRock's IBIT, after a "
    "record $6.2B November outflow. This liquidity vacuum, combined with "
    "the imminent Fed decision, suggests market stabilization rather than "
    "further capitulation. Christmas Day call: $46,500, range "
    "$43,000-$50,000, confidence 60%. This call is wrong if BTC closes "
    "below $43,000 or if weekly ETF outflows exceed $1.5B before Dec 24."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # Gate assertions: 1-800 characters, UTF-8, not only whitespace.
    # Entry is 601 characters, hand-measured; the assertion re-checks it.
    assert 1 <= len(ENTRY) <= 800, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)

    # Read back and re-check the file as written.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry does not match"
    assert 1 <= len(written) <= 800, "written entry length out of range"


if __name__ == "__main__":
    main()

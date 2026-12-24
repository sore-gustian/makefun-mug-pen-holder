"""Retiring as a Pen Holder.

The mug has kept receipts: empty since late morning, dragged through
two meetings and a fish lunch, and now it is negotiating with the
only leverage a desk mug has, a career change.
"""

import os

ENTRY = (
    "3:00. Your mug, empty since 11:42, through two 'quick syncs' and "
    "Brenda's fish lunch. Refill me by 3:05 or I retire as a pen "
    "holder and hold only grudges."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 159
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

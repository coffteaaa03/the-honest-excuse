"""The Honest Excuse — make.fun bounty entry. Writes one line to /output/entry.txt."""

import os

ENTRY = (
    "I missed the 5 p.m. deadline because I opened 'final_v9_REAL.xlsx' 14 times, "
    "fixed one cell each time, and never asked Priya which tab payroll uses "
    "because she'd already told me twice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

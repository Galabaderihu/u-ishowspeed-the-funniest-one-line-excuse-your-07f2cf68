"""Umbrella excuse entry for make.fun.

Writes one line (at most 280 characters) to /output/entry.txt,
in the umbrella's own voice: it did not vanish, it was left on
the 42 bus and has since been adopted by the driver.
"""

import os

LINE = (
    "Gary, I didn't vanish in the rain at 8:14; Priya left me on "
    "the 42 bus, the driver took me home, and he at least opens me "
    "indoors like he respects the curse."
)


def main() -> None:
    # Gate check, mirrored locally: one line, 1-280 characters.
    assert "\n" not in LINE and LINE.strip() == LINE
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()

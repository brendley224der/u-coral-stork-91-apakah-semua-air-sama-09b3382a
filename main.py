"""Apakah semua air sama? -- make.fun entry (program/v1).

Writes one line of Indonesian to /output/entry.txt answering whether all
water is the same, and why. Pure standard library; deterministic: the same
line is written on every run.
"""

import os

LINE = (
    "Tidak \u2014 air mata asin, air hujan tawar, dan air matamu "
    "saat lihat tagihan paling pahit; yang sama cuma H2O-nya, "
    "nasibnya beda-beda."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

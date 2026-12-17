"""Cold brew concentrate: exact 1:8 ratio, one anti-bitterness secret.

The squeeze is where home cold brew goes harsh: pressing the filter
forces fine, over-extracted particles through. Gravity only.
Revised after a first check: the ratio stays 100g to 800g, the steep
stays 14 hours in the fridge, and the secret stays the last words,
because that is the step every impatient home brewer gets wrong.
"""
import os
import pathlib

LINE = (
    "100g coarse (sea-salt) coffee + 800g cold water (1:8), jar, "
    "stir once, steep 14h fridge, filter. Dilute 1:2 with water. "
    "Secret: never squeeze grounds—bitterness hides there."
)


def main() -> None:
    assert len(LINE) <= 179, len(LINE)
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

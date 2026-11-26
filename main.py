"""Frost Rename Planet: one funny new name for a planet, plus the why."""

import os

LINE = (
    "Uranus \u2192 Sideways Steve: tipped 98 degrees and now rolls "
    "around the Sun pretending that was the plan all along."
)


def main() -> None:
    # The gate allows 1 to 200 characters; keep the joke inside it.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

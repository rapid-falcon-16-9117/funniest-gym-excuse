"""The Funniest Gym Excuse (make.fun, program/v1).

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output).
"""

import os

LINE = (
    "Doctor's note: 'Patient is allergic to leg day.' Signed, Dr. Me, "
    "after 3 squats, 2 tears, and a groan so loud the front desk offered "
    "me a chair."
)


def main() -> None:
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit(
            f"entry must be 1-200 non-blank characters, got {len(LINE)}"
        )
    # Self-check: one line only, inside the 90-160 winner sweet spot.
    if "\n" in LINE.strip() or not (90 <= len(LINE) <= 160):
        raise SystemExit(
            f"entry fails self-check: {len(LINE)} chars, "
            f"newlines={LINE.count(chr(10))}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()

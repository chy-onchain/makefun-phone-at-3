"""Write the phone-at-3% one-liner to entry.txt.

At 3% the phone is not dying, it is unionizing: one charger, a dark
room, and no more filming concerts from the back row.
"""

from pathlib import Path

ENTRY = (
    "At 3%, I'm not dying, I'm unionizing: one charger, a dark room, "
    "and no more filming concerts from the back row."
)
MAX_CHARS = 140


def main() -> None:
    assert chr(10) not in ENTRY, "entry must be exactly one line"
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + chr(10), encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

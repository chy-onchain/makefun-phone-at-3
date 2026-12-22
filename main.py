from pathlib import Path

ENTRY = (
    "At 3%, I'm not dying, I'm unionizing: one charger, a dark room, "
    "and no more filming concerts from the back row."
)

if __name__ == "__main__":
    Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

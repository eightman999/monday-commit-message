import os
from pathlib import Path

OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))
ENTRY_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text("fix: undo Friday's 'one tiny change' that somehow touched 43 files, two databases, and everyone's weekend\n", encoding="utf-8")


if __name__ == "__main__":
    main()

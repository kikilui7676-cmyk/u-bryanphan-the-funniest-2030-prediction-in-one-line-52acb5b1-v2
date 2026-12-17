import os
from pathlib import Path

ENTRY = (
    "In 2030, my fridge locked the last slice of cake at 2 a.m. because "
    "my smartwatch had snitched about my second lunch."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    destination = Path(output_dir) / "entry.txt" if output_dir else Path("entry.txt")
    if output_dir:
        destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

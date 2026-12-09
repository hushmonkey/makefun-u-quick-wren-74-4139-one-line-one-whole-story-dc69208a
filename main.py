"""One Line, One Whole Story: writes the entry line to /output/entry.txt."""
from pathlib import Path

ENTRY = (
    "He wrote the letter every Sunday for thirty years to the address that "
    "never wrote back, then moved house, and the forwarding note said only: "
    "she reads them now."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

"""Write one excuse for oversleeping to /output/entry.txt."""

from pathlib import Path

LINE = "I woke at 5, felt proud of my extra hour, and celebrated by spending it asleep."


def main() -> None:
    if not 1 <= len(LINE) <= 120 or LINE != LINE.strip() or "\n" in LINE:
        raise ValueError(f"line must be one trimmed line of 1-120 characters, got {len(LINE)}")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

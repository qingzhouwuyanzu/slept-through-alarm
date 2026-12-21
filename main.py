"""Write the competition entry line to /output/entry.txt."""

import os

LINE = "Sorry, I set three alarms, but dream-me snoozed all three and left a sticky note on my forehead saying 'handled.'"


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"Line must be 1-140 characters, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()

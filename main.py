"""Last Words at One Percent: the last line a phone battery says at 1%.

Writes one line of plain text to /output/entry.txt (gate: 1-200 chars).
"""
import os

LINE = "I spent my last 1% texting your ex 'I miss you' from your number. She replied in 4 seconds. You never did."


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"gate fail: line is {len(LINE)} chars, must be 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()

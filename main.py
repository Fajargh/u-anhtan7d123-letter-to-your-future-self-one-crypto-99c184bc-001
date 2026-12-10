"""Letter to Your Future Self: One Crypto Lesson.

Writes one short personal letter (1-500 characters) to /output/entry.txt.
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you sold at 2 a.m. because the chart was bleeding "
    "red and your thumb was shaking? By morning it had bounced back, and "
    "all you'd really sold was your sleep. The loss was small. The lesson "
    "wasn't: never let a red candle decide for you. Wait for daylight. "
    "Wait for your head to clear.\n"
    "\n"
    "You're still here. That's the whole point.\n"
    "\n"
    "— Me, still learning"
)


def main() -> None:
    text = LETTER
    assert 1 <= len(text) <= 500, f"letter must be 1-500 chars, got {len(text)}"
    assert text.strip(), "letter must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()

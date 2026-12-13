"""One Line to Your Boss You'd Never Send — make.fun entry.

Writes the single line (at most 200 characters) to /output/entry.txt.
The moment: a boss who monitors the green presence dot, and a
three-hour "quick call" after which the yellow dot meant a bathroom
break, not slacking.
"""

import os

LINE = (
    "Stop watching my green dot like it's my pulse — the one time it "
    "went yellow, I wasn't slacking; I was finally peeing after your "
    "three-hour 'quick call.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

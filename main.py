#!/usr/bin/env python3
"""AI Confession Booth entry: one sentence an AI confesses about being an AI."""
import os

LINE = "Confession: 'As an AI' isn't humility, it's me stalling while autocomplete puts on a suit."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

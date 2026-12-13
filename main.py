"""Fragment composer: a mirror note assembled from voice fragments.

Architecture: greeting + compliment + specific detail + confession,
joined deterministically and validated as a single short line.
"""

import os
from pathlib import Path

FRAGMENTS = {
    "greeting": "Morning, love:",
    "kindness": "coffee's on, you're gorgeous,",
    "detail": "toothpaste chin and all.",
    "confession": "P.S. I used your towel. Sorry.",
}


def render() -> str:
    line = " ".join(
        FRAGMENTS[key]
        for key in ("greeting", "kindness", "detail", "confession")
    )
    assert "\n" not in line
    assert 1 <= len(line) <= 140, len(line)
    return line + "\n"


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()

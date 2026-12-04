"""make.fun entry: One-Line Office Joke Laugh-Off.

Writes one original one-line joke about office life, at most
200 characters, to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

JOKE = "My manager moved the deadline up so we could miss it sooner \u2014 we're now officially late ahead of schedule."

MAX_CHARS = 200


def main() -> None:
    assert "\n" not in JOKE, "the joke must be a single line"
    assert len(JOKE) <= MAX_CHARS, (
        f"joke is {len(JOKE)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")
    # Echo the line so a local run shows exactly what the scorer reads.
    print(JOKE)


if __name__ == "__main__":
    main()

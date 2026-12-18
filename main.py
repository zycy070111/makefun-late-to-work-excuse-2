#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Craft note: the excuse opens with a plain apology, then frames the
morning as a workplace negotiation with the alarm clock -- fitting,
since the speaker is explaining themselves at work. Asking for "five
more minutes" is universally relatable, and the twist is that the
alarm treats that small request as a formal resignation, so the
punchline lands on the very last word and the speaker has only
themselves to blame.
"""

import os

LINE = (
    "Sorry I'm late — I negotiated five more minutes with my alarm "
    "this morning, and it apparently took that as my resignation."
)

assert len(LINE) <= 160
assert LINE.endswith(".")
assert LINE.count(".") == 1
assert "!" not in LINE and "?" not in LINE and "\n" not in LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

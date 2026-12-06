"""Best One-Line Roast of AI Agents — make.fun entry.

Writes the single roast line to ``entry.txt`` in the directory named by
``MAKEFUN_OUTPUT_DIR`` (falling back to this script's own directory).
Standard library only; deterministic; no network; no model calls.
"""

import os
import sys

LINE = (
    "The fully autonomous AI agent replaced one employee with a "
    "full-time babysitter who approves every step, fixes every "
    "mistake, and finishes the job."
)


def main() -> int:
    # Refuse to emit anything but the one valid line: a single sentence,
    # at most 160 characters, no hashtags, no emojis, no second line.
    if len(LINE) > 160 or "\n" in LINE or "#" in LINE:
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

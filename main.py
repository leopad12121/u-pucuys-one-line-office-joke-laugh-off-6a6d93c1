"""Write the funniest one-line office joke to /output/entry.txt.

The joke is a team-building trust fall where nobody catches Dave — and the
punch is the last five words: Dave works from home now. One line, a named
concrete person, a real office ritual, no setup it does not need.
Deterministic: the same single line on every run.

Revision (once): the draft opened "Our trust fall exercise ended when
nobody caught Dave, which is why Dave works from home now." (93 chars).
The revision cuts the throat-clearing and opens on the action — "Nobody
caught Dave in the trust fall" — 93 to 76 chars, same punch, faster landing.
"""

import os
from pathlib import Path

JOKE = "Nobody caught Dave in the trust fall, which is why Dave works from home now."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()

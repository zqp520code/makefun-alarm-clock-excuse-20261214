"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Writes a single funny line in the alarm clock's own voice to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). The bounty gate
allows 1-200 characters; the brief asks for one English line, at most
200 characters, with no lists or links.
"""

import os
from pathlib import Path

LINE = "I rang at 7:00, you buried me under a pillow like evidence, then blamed me at 9:00 for not testifying louder."

if not 1 <= len(LINE) <= 200:
    raise ValueError(f"entry must be 1-200 characters, got {len(LINE)}")
if not LINE.strip():
    raise ValueError("entry must not be only white space")
if "\n" in LINE or "\r" in LINE:
    raise ValueError("entry must be a single line")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

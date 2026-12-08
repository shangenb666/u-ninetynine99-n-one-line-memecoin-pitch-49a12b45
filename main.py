"""Write the entry line for make.fun's "One-Line Memecoin Pitch" bounty.

The coin is ProbablyNothing ($PRBLY), a name that makes people smile and
belongs with the pitch: pitched with a completely straight face, it is a
deflationary store of value with 41 trillion tokens in fixed supply, a
roadmap ending Q3 2027, and 12,847 holders who have all agreed never to sell
at the same time — which is, of course, exactly why it is probably nothing.
The name and the pitch are one joke: the deadpan promise (a supply, a date,
a holder count) is the setup, and the holders' pact is the punchline that
lands on a concrete claim rather than a comment. Quotable the next day
because the name is the verdict on the pitch.
The program writes the line to entry.txt under the output directory and
nothing else, so two runs leave byte-identical files. Standard library only,
no network.
"""

import os
import sys
from pathlib import Path

LINE = "ProbablyNothing ($PRBLY) is a deflationary store of value: 41 trillion tokens, fixed supply, a roadmap ending Q3 2027, and 12,847 holders who have all agreed never to sell at the same time."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if "\n" in LINE or "\r" in LINE:
        sys.exit("line must be a single line")
    if LINE.count(".") != 1:
        sys.exit("line must be exactly one sentence")
    if not 1 <= len(LINE) <= 199:
        sys.exit("line must be no longer than 199 characters")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")

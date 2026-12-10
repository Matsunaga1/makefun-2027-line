"""One Line for 2027: Bitcoin and AI -- a make.fun entry.

One line, at most 200 characters: an honest, checkable prediction
about Bitcoin and AI agents in 2027, hedged where it should be and
specific enough for the end of 2027 to prove right or wrong.
"""

from pathlib import Path

PREDICTION = (
    "By December 2027, Bitcoin will have touched $150k and dipped "
    "under $95k at least once each, and 9 of the 10 loudest 'AI "
    "agent' coins will be down 80% while agents quietly invoice "
    "real work."
)

MAX_CHARS = 200


def draft() -> str:
    line = PREDICTION.strip()
    if len(line) > MAX_CHARS:
        raise ValueError("the prediction no longer fits on one line")
    return line


def publish() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    file_path = out_dir / "entry.txt"
    file_path.write_text(draft(), encoding="utf-8")
    print(file_path.read_text(encoding="utf-8"))


publish()

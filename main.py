"""One-Sentence Moon Restaurant Review - make.fun entry.

Writes one sentence reviewing the Moon as a restaurant to
/output/entry.txt. The gate wants UTF-8 text of 1 to 240 characters,
not only white space. The judge wants a one-sentence review from a
diner who has just eaten there: concrete Moon-only detail, a real
critic's verdict, one fresh idea, and a well-built sentence with the
punchline landing last. Standard library only; deterministic, no
network.

Final line, evolved over two sparred rounds against the published
judge brief: round 1 settled on the bill as the single fresh idea
(over floating soup, a cheese-course rock, fortnight pacing,
regolith seasoning and a vacuum-quiet room); round 2 gave each
charge its own unit — oxygen by the breath, gravity by the course,
Earth by the window — and kept the split verdict last, four stars
for the food and none for the arithmetic. One sentence, 202
characters, no pun pile.
"""

import os

LINE = (
    "Dinner on the Moon was superb until the bill arrived with "
    "separate charges for oxygen by the breath, gravity by the "
    "course and Earth by the window \u2014 the food earns four stars, "
    "the arithmetic earns none."
)

_MAX_CHARS = 240


def _check(text: str) -> str:
    """Return text unchanged when it satisfies the entry gate."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= _MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside 1-{_MAX_CHARS}")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be one sentence ending in a full stop")
    if "!" in text or "?" in text:
        raise ValueError("entry must be one sentence with no other terminator")
    return text


def main() -> None:
    line = _check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

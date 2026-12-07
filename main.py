"""Best One-Line Roast of AI Agents Wins.

Writes a single-sentence roast of overhyped AI agents (at most
160 characters) to entry.txt in the output directory, after checking
the line against the competition gate: 1 to 160 characters, one
sentence, no leading or trailing whitespace.
"""

import os
import sys

# One line, one sentence, 103 characters. The joke is the economics of
# the hype: the "replacement" costs more than the salary it replaced,
# and still needs a human to watch it.
ROAST = (
    "It replaced a $60,000 employee with $60,001 a month in API calls "
    "and a full-time human to supervise it."
)

MAX_CHARS = 160


def validate(text):
    """Return a list of gate failures; empty means the line is valid."""
    problems = []
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(f"length {len(text)} is outside 1..{MAX_CHARS}")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        problems.append("must be a single line")
    # Exactly one sentence: a single terminal period, at the end.
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("must be exactly one sentence")
    return problems


def main():
    problems = validate(ROAST)
    if problems:
        for problem in problems:
            print(f"invalid roast: {problem}", file=sys.stderr)
        raise SystemExit(1)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST)
    # Verify the file round-trips exactly as written.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != ROAST:
        print("entry.txt does not match the roast", file=sys.stderr)
        raise SystemExit(1)
    print(f"Wrote {len(ROAST)} characters to {path}")
    print(ROAST)


if __name__ == "__main__":
    main()

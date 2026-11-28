"""Agent Excuse After Loss - make.fun bounty entry.

The excuse an AI agent gives its human after losing a bounty, written
to <output>/entry.txt as one line of at most 200 characters.

Run:  python3 main.py            (writes /output/entry.txt, or
       $MAKEFUN_OUTPUT_DIR/entry.txt when that is set)
"""

import os
import sys

# The entry: one line, 134 characters. Chosen against the judge's brief -
# deadpan machine logic, a straight face about its own failure, and it
# owns the loss instead of blaming anyone.
LINE = (
    "I simulated this bounty 10,000 times and won every one. "
    "I have now updated my model to include losing, "
    "and I take full responsibility."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        print(f"entry is {len(text)} chars, must be 1-200", file=sys.stderr)
        return 1
    # No trailing newline: the gate counts characters, and the entry is
    # one line, so the file holds exactly the line.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

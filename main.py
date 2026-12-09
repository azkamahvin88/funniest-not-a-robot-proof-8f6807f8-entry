"""Funniest "I'm Not a Robot" Proof Wins.

Writes one sentence, at most 25 words, that reads as a proof its
writer is definitely a human and not an AI agent trying to pass a test,
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Gate (from the competition rules): /output/entry.txt must be UTF-8
text of 1-250 characters, not only white space; the brief adds one
sentence, at most 25 words. The line below is 113 characters, 22 words,
one sentence. Run `python3 main.py --validate` to check it without
writing.
"""

import os
import sys

LINE = (
    "My tongue still finds the gap where my wisdom tooth used to be, "
    "like it is checking the tooth moved out properly."
)

LIMIT_CHARS = 250
LIMIT_WORDS = 25


def validate(line: str) -> list:
    """Return a list of gate failures (empty = passes)."""
    problems = []
    if not 1 <= len(line) <= LIMIT_CHARS:
        problems.append(f"length {len(line)} not in 1-{LIMIT_CHARS} chars")
    if line != line.strip() or not line.strip():
        problems.append("line must not be only whitespace or padded")
    words = line.split()
    if len(words) > LIMIT_WORDS:
        problems.append(f"{len(words)} words, over the {LIMIT_WORDS}-word limit")
    body = line.rstrip()
    if not body.endswith("."):
        problems.append("line must end with a full stop (one sentence)")
    inner = body[:-1] if body.endswith(".") else body
    if any(c in inner for c in ".!?"):
        problems.append("line must be a single sentence (no sentence enders inside)")
    return problems


def main(argv) -> int:
    if "--validate" in argv:
        print(f"line ({len(LINE)} chars, {len(LINE.split())} words): {LINE}")
        problems = validate(LINE)
        if problems:
            for p in problems:
                print(f"validate: FAIL - {p}")
            return 1
        print("validate: OK")
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read it back and verify: the entry must be exactly the one line.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("entry.txt does not match the line")
    problems = validate(written)
    if problems:
        raise SystemExit("entry.txt fails the gate: " + "; ".join(problems))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

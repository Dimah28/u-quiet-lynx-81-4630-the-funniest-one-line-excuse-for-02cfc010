"""The Funniest One-Line Excuse for Being Late.

Entry (90 chars, 1 line): "My alarm went off, I snoozed it once, and it
retaliated by hiding my left shoe until 9:47."

One mechanism, three beats: one snooze -> the alarm retaliates ->
the left shoe is hidden until 9:47. Specific details (one snooze,
left shoe, 9:47) keep it dry, specific and surprising, not a
generic "traffic was bad" template.
"""

import os
import sys

# Deterministic entry: fixed string, no randomness, no I/O besides output.
ENTRY = "My alarm went off, I snoozed it once, and it retaliated by hiding my left shoe until 9:47."


def validate_entry(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= 120):
        raise ValueError("entry must be 1-120 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main():
    entry = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())

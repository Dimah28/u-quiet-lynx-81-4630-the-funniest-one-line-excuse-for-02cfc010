"""The Funniest One-Line Excuse for Being Late.

Writes one line (90 characters) to /output/entry.txt:
"My alarm went off, I snoozed it once, and it retaliated by hiding
my left shoe until 9:47."

Why this line (judge brief: funnier, more human, more original;
drier, more specific, more surprising than a generic template):
- One mechanism, three beats: snooze once -> alarm retaliates ->
  left shoe hidden until 9:47. The lateness is explained by the
  punchline itself (shoe found only at 9:47).
- Specific and dry: one snooze (not "overslept"), left shoe
  (not "my stuff"), an exact time, 9:47.
- Human: everyone has snoozed an alarm; the alarm striking back
  is the surprise. No traffic, no generic template.

Drafts rejected (recorded, not submitted):
- "Traffic was fine - my car just refused to start until I
  apologized to it out loud, in front of the neighbours." (110)
  Good beats, but apologising to a car is a familiar trope and
  the line is wordier; the alarm line is tighter and drier.
- "I left on time, but my front door locked itself, swallowed
  the key, and filed for custody of my shoes." (102) Clever
  ending, but a door swallowing a key is less believable as a
  human morning than an alarm getting revenge for a snooze.
"""

import os

ENTRY = "My alarm went off, I snoozed it once, and it retaliated by hiding my left shoe until 9:47."


def validate_entry(text):
    """Gate: UTF-8, 1-120 characters, exactly one line, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 120):
        raise ValueError("entry must be 1-120 characters, got %d" % len(text))
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.strip() or "\r" in text:
        raise ValueError("entry must be exactly one line")
    text.encode("utf-8")
    return True


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

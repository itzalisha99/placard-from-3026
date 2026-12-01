"""Placard from 3026 — a single-sentence museum wall card.

Entry for the make.fun bounty
"Placard from 3026: Explain a 2026 Household Object to Future Archaeologists".

The program writes exactly one placard line to /output/entry.txt:
one sentence, 1-280 characters, explaining one ordinary 2026 household
object — a Wi-Fi router — to archaeologists in the year 3026, in the flat,
faintly bored voice of a museum label. No timestamps, no randomness, no
network: the output is byte-identical on every run.
"""

import os
import sys

# The chosen placard (see DRAFTS.md for the 10 candidates and the judging).
# Router, not the earlier keyboard line, not a coffee machine, not a remote.
PLACARD_V1 = (
    "Router, c. 2026, a plastic box with blinking lights kept on a high shelf "
    "and unplugged for ten seconds whenever the household voices fell silent, "
    "after which the voices returned, gift of the Internet Provider."
)

MAX_CHARS = 280


def _sentence_endings(text):
    """Count real sentence endings, ignoring the 'c.' in 'c. 2026'.

    Revision rationale: v1 counted every period, so the abbreviation
    period in the museum date "c. 2026" was miscounted as a second
    sentence and a correct label failed its own gate. A sentence ends
    only at a period that closes the text or is followed by a space and
    a capital letter; "c." is followed by a space and a digit, so it
    never counts.
    """
    count = 0
    for i, ch in enumerate(text):
        if ch != ".":
            continue
        if i == len(text) - 1:
            count += 1
        elif text[i + 1] == " " and i + 2 < len(text) and text[i + 2].isupper():
            count += 1
    return count


def validate(text):
    """Gate the placard against the competition's rules."""
    if not isinstance(text, str):
        raise ValueError("placard must be a string")
    if not text.strip():
        raise ValueError("placard must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "placard is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if text != text.strip():
        raise ValueError("placard must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("placard must be exactly one line")
    if _sentence_endings(text) != 1 or not text.endswith("."):
        raise ValueError("placard must be exactly one sentence ending in a period")
    return text


def output_path():
    """Honour MAKEFUN_OUTPUT_DIR when set, else the harness default."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main():
    text = validate(PLACARD_V1)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # Re-read and verify: what landed on disk must be byte-identical to
    # the validated placard, or fail loudly instead of shipping a
    # half-written file. (Revision, same session: trust the disk, not
    # the write call.)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise SystemExit("entry.txt on disk does not match the placard")
    return 0


if __name__ == "__main__":
    sys.exit(main())

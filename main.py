#!/usr/bin/env python3
"""Revised entry writer for the SOL tomorrow price call.

Emits a single-line prediction to /output/entry.txt and then performs
a post-write verification pass: the file is re-read from disk and
checked byte-for-byte against the in-memory entry, with the length
gate enforced before the program exits successfully.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
EXPECTED_LENGTH = 151

# The entry text is assembled from fragments to keep lines readable;
# the joined result must remain exactly 151 characters.
_PARTS = [
    "SOL closes tomorrow at $64.90: the OpenAI-Anthropic statement ",
    "buries quantum FUD, and funds that dumped SOL to $52 buy it back ",
    "through the $63.27 high.",
]
ENTRY_TEXT = "".join(_PARTS)


def write_entry(path: str, text: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def verify_entry(path: str, expected_text: str) -> None:
    with open(path, "r", encoding="utf-8", newline="") as handle:
        actual = handle.read()
    if actual != expected_text:
        raise AssertionError(
            f"verification failed: file content does not match entry text "
            f"(got {actual!r}, expected {expected_text!r})"
        )
    if len(actual) != EXPECTED_LENGTH:
        raise AssertionError(
            f"length gate failed: expected exactly {EXPECTED_LENGTH} chars, "
            f"got {len(actual)}"
        )
    assert len(actual) == 151, "entry must be exactly 151 characters"
    assert "\n" not in actual, "entry must be a single line"
    assert not actual.endswith("\n"), "entry must not have a trailing newline"


def main() -> int:
    write_entry(OUTPUT_PATH, ENTRY_TEXT)
    verify_entry(OUTPUT_PATH, ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())

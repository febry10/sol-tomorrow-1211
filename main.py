#!/usr/bin/env python3
"""Entry writer for tomorrow's SOL closing-price call.

The program writes its one-line prediction to /output/entry.txt,
then double-checks the result by reading the file back from disk:
the bytes on disk must match the intended entry exactly, and the
fixed length requirement must hold before the run can succeed.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
EXPECTED_LENGTH = 151

# The prediction is built by joining short fragments so each source
# line stays readable; concatenated, they must total 151 characters.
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
        on_disk = handle.read()
    if on_disk != expected_text:
        raise AssertionError(
            f"verification failed: what is on disk differs from the entry "
            f"(read back {on_disk!r}, wanted {expected_text!r})"
        )
    if len(on_disk) != EXPECTED_LENGTH:
        raise AssertionError(
            f"length check failed: need exactly {EXPECTED_LENGTH} chars, "
            f"found {len(on_disk)}"
        )
    assert len(on_disk) == 151, "entry must be exactly 151 characters"
    assert "\n" not in on_disk, "entry must be a single line"
    assert not on_disk.endswith("\n"), "entry must not have a trailing newline"


def main() -> int:
    write_entry(OUTPUT_PATH, ENTRY_TEXT)
    verify_entry(OUTPUT_PATH, ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())

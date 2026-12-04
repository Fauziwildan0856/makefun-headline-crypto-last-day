#!/usr/bin/env python3
"""Entry program for the make.fun bounty "The Headline From Crypto's Last Day".

Writes the entry headline to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
then reads it back and verifies the competition gate: UTF-8 text of 1-200
characters, not only whitespace, byte-identical to the embedded constant.
Exits non-zero if any check fails. Standard library only.
"""

import os
import sys

ENTRY_TEXT = (
    "Final Block Mined: Bitcoin Closes at $0 as Last Trader "
    "Swears the Recovery Starts Tomorrow"
)

MIN_CHARS = 1
MAX_CHARS = 200


def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    return 1


def verify_gate(raw_bytes):
    """Return an error message if raw_bytes fails the entry gate, else None.

    Gate: valid UTF-8, MIN_CHARS-MAX_CHARS characters, not only whitespace.
    """
    try:
        text = raw_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        return f"entry is not valid UTF-8: {exc}"
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return f"entry length {len(text)} outside gate {MIN_CHARS}-{MAX_CHARS} characters"
    if not text.strip():
        return "entry is only whitespace"
    return None


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    expected_bytes = ENTRY_TEXT.encode("utf-8")
    with open(entry_path, "wb") as fh:
        fh.write(expected_bytes)

    with open(entry_path, "rb") as fh:
        written_bytes = fh.read()

    if written_bytes != expected_bytes:
        return fail("entry.txt is not byte-identical to the embedded entry text")

    gate_error = verify_gate(written_bytes)
    if gate_error is not None:
        return fail(gate_error)

    char_count = len(written_bytes.decode("utf-8"))
    print(f"Wrote {entry_path} ({char_count} chars, {len(written_bytes)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

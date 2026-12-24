#!/usr/bin/env python3
"""Write the Empty Mug entry text to the output file."""

import os

ENTRY = (
    "3 PM, empty mug. Refill me now, or I'm stamping a wet brown ring "
    "right onto that contract you just printed."
)


def pick_output_path():
    """Prefer the scorer's /output directory when it is usable.

    The gate expects /output/entry.txt. When /output does not exist or
    is not writable (a plain local run), fall back to entry.txt beside
    this script so the same command works anywhere. The repo directory
    itself is never written to when /output is in use.
    """
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    script_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(script_dir, "entry.txt")


def main():
    out_path = pick_output_path()
    # No trailing newline: the file is exactly the entry text.
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # The scorer reads the file as a different user, so force 0644
    # regardless of the umask this process inherited.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()

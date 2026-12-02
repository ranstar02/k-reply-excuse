#!/usr/bin/env python3
"""k-reply-excuse — one-line excuse for replying "k" to a three-paragraph message.

Writes a single original excuse line (no trailing newline) to
/output/entry.txt, falling back to ./output/entry.txt when /output is
not writable. No dependencies, no network, deterministic output.
"""

import os

EXCUSE = (
    "I read all three paragraphs, drafted a reply so thoughtful it had "
    "bullet points, then remembered I process feelings on a dial-up modem, "
    "so 'k' was the only honest word I had left."
)


def write_entry(path: str) -> None:
    """Write the excuse line to path (no trailing newline)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


def main() -> None:
    for target in ("/output/entry.txt", "./output/entry.txt"):
        try:
            write_entry(target)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any output path")


if __name__ == "__main__":
    main()

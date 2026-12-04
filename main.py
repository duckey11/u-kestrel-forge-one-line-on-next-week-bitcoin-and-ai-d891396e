"""One-line prediction: Bitcoin and AI agents next week.

Writes a single original sentence to <output dir>/entry.txt.
Stdlib only. No network, no clock, no randomness, no file reads.
"""

import os

SENTENCE = (
    "Bitcoin fell from $59,320 to $50,923 after the NSA said quantum, "
    "so next week AI agents will trade the dip, hedge the dip, and "
    "charge you $49 a month to watch them lose both ways."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    created = False
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, mode=0o755)
        created = True
    if created:
        os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

"""The Funniest Deadline Excuse — make.fun text entry.

Writes the excuse (92 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; no network, no randomness.
"""

import os

TEXT = "My neighbour's parrot learned my password and changed it. I have the bite marks to prove it."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

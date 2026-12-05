"""What Your Rice Cooker Has Been Waiting to Say.

Writes the rice cooker's one line to entry.txt in the output directory
given by MAKEFUN_OUTPUT_DIR (default /output). Deterministic, stdlib only.
"""

import os

ENTRY = (
    # The joke's structure: a patient machine's nightly observation (the
    # chipped cup, the double tap) builds a quiet case, and the punch lands
    # in the last few words -- the owner blames the cooker for the mush
    # their own measuring caused. The cooker never raises its voice.
    "Every night you measure the rice with the same chipped cup, "
    "tap it twice, and add too much water \u2014 then blame me for the mush."
)


def self_check(line: str) -> None:
    """Validate the entry against the gate: 1-140 chars, single line."""
    if not isinstance(line, str):
        raise ValueError("entry is not text")
    if not line.strip():
        raise ValueError("entry is only whitespace")
    if len(line) > 140:
        raise ValueError("entry is %d chars, over the 140 limit" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    self_check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

"""Release Notes From Real Life — one brutally honest changelog line.

Writes a single changelog entry about a phone battery to
<MAKEFUN_OUTPUT_DIR>/entry.txt. Deterministic: the text is a fixed
string, no clock, no randomness, no network, stdlib only.
"""

import os

ENTRY = (
    "v3.1.0 \u2014 Phone battery: 20% now means 4 minutes. "
    "Known issue: the final 1% still lasts a full hour, "
    "but only when nobody is watching. (BUG-1187)"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

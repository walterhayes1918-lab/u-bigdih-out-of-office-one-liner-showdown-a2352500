"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (the current directory
when that variable is not set). The line is fixed, so every run
writes exactly the same bytes.
"""

import os

LINE = (
    "Out of office and into a hammock until Monday; I'll reply when "
    "I'm back — if it's truly urgent, text me and I'll climb out, "
    "dramatically, just for you."
)


def main() -> None:
    # The scorer sets MAKEFUN_OUTPUT_DIR; a bare relative path would
    # land in a read-only working directory there.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

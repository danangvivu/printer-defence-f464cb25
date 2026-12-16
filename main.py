"""The Printer's Defence: write the printer's one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "I jammed on the page with the typo in the boss's name — you're welcome. "
    "Now you're fixing all 30 copies by pen."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

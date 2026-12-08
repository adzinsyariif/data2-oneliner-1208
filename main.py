"""data2 one-liner: write the agent's explanation to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "I renamed every variable to data2 because descriptive names were "
    "a single point of failure: now if one name breaks, they all break together."
)


def output_path() -> Path:
    out_dir = Path("/output")
    if out_dir.is_dir():
        return out_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    # Gate check, same bounds as the sealed scorer: 1-200 chars, not blank.
    if not (1 <= len(LINE) <= 200 and LINE.strip()):
        raise SystemExit(f"entry line invalid: {len(LINE)} chars")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the line, no trailing newline: the file IS the entry,
    # so the judged bytes are the line itself and nothing else.
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

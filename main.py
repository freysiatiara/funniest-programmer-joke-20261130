"""One-line programmer joke entry.

Bounty: u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802
("The One-Liner Room: Funniest Programmer Joke").

Writes the single chosen joke line to the output file.
"""

import os
from pathlib import Path

LINE = "I renamed the variable to something honest: `still_broken_but_quieter`."

SLUG = "u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802"


def resolve_output_path() -> Path:
    """Resolve the output path without ever relying on the cwd."""
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return Path(entry_output)
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return Path(base) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    line = LINE
    if not line or not line.strip():
        raise ValueError("joke line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("joke line must be a single line")
    if line != line.strip():
        raise ValueError("joke line must not have leading or trailing whitespace")
    if not 1 <= len(line) <= 140:
        raise ValueError("joke line must be 1-140 characters")

    out = resolve_output_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()

"""Copy the gym-excuse entry to the make.fun output directory.

Reads entry.txt from the repository root, checks it against the
competition gate (UTF-8 text, 1 to 200 characters, not only
whitespace), and writes it byte-identical to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python 3.13 standard library only: os, sys and pathlib.
"""

import os
import sys
from pathlib import Path


MAX_ENTRY_LENGTH = 200
MIN_ENTRY_LENGTH = 1


def validate_entry(text: str) -> str | None:
    """Return a specific error message when text fails the gate, else None."""
    if not MIN_ENTRY_LENGTH <= len(text) <= MAX_ENTRY_LENGTH:
        return (f"entry is {len(text)} characters, "
                f"gate needs {MIN_ENTRY_LENGTH}-{MAX_ENTRY_LENGTH}")
    if not text.strip():
        return "entry is only whitespace"
    return None


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    source = repo_root / "entry.txt"
    try:
        text = source.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("entry.txt not found next to main.py", file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print("entry.txt is not valid UTF-8", file=sys.stderr)
        return 1
    error = validate_entry(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    destination = Path(out_dir) / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

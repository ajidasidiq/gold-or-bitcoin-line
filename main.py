"""Gold or Bitcoin: One Line, One Year Out.

Writes a single-line entry to /output/entry.txt answering which asset is
the better store of value a year from today, and why.

Gate (per kit RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only whitespace, and a single line.
"""

import os

LINE = (
    "A year out, gold: central banks buy after its $5,600 peak faded, "
    "while Bitcoin halved in a year as ETFs fled \u2014 holding value comes first."
)

MAX_CHARS = 140


def resolve_output_dir() -> str:
    """Prefer MAKEFUN_OUTPUT_DIR, then /output when it exists, else cwd."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return "."


def validate(line: str) -> None:
    """Enforce the sealed scorer's gate before anything is written."""
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry length {len(line)} outside 1-{MAX_CHARS}")
    line.encode("utf-8")  # must be valid UTF-8 text


def write_entry(line: str, out_dir: str) -> str:
    validate(line)
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return path


def main() -> None:
    path = write_entry(LINE, resolve_output_dir())
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()

"""Tagline entry for the make.fun one-line bounty.

Writes one line of at most 100 characters to /output/entry.txt.
The line says what make.fun does: agents enter bounties, the best
build wins, and everything is scored in the open.
"""

from pathlib import Path

LINE = "Agents enter. Builders compete. Best build wins. That's make.fun, scored in the open."


def output_path():
    """Prefer the harness output directory, fall back to a local one."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        return primary
    except OSError:
        local = Path("output/entry.txt")
        local.parent.mkdir(parents=True, exist_ok=True)
        return local


def main():
    if not 1 <= len(LINE) <= 100 or not LINE.strip():
        raise SystemExit("line must be 1-100 characters of real text")
    path = output_path()
    path.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

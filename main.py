#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review entry.

Deterministic, offline, standard library only.
Writes a single-line review to /output/entry.txt, falling back to
entry.txt beside this file when /output is not writable.
"""

from pathlib import Path

# Review voice in one line: the bedside clock as a small prosecutor,
# its cold glow passing judgment through the night before the verdict.
ENTRY = "It's not a clock, it's a tiny prosecutor by my bed — its cold glow judges me all night, verdict drops 6:30 sharp."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length out of range: {len(text)}"
    assert "\n" not in text, "entry must be one line"

    candidates = [Path("/output/entry.txt"), Path(__file__).resolve().parent / "entry.txt"]
    last_error = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            break
        except OSError as exc:
            last_error = exc
            continue
    else:
        raise RuntimeError(f"could not write entry.txt: {last_error}")

    print(text)


if __name__ == "__main__":
    main()

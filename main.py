#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes the entry line to /output/entry.txt. The prediction, in short:
agents will spend in stablecoins and save in Bitcoin, and custody --
not payments -- is where Bitcoin will bite them first. A public
seven-figure loss from an agent-held wallet is the event that pushes
platforms to cap agent spends behind human approval. Confidence: 60%.
"""

from pathlib import Path

LINE = (
    "In 2027 agents will spend stablecoins and save Bitcoin, until a public "
    "seven-figure loss from an agent's BTC wallet makes at least three "
    "platforms cap spends behind human approval. 60% confident."
)


def output_path() -> Path:
    """Prefer the harness output directory; fall back to a local one."""
    harness_dir = Path("/output")
    if harness_dir.is_dir():
        return harness_dir / "entry.txt"
    local_dir = Path("output")
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir / "entry.txt"


def validate(line: str) -> None:
    """Gate checks, mirrored locally so a bad edit fails before submit."""
    assert 1 <= len(line) <= 200, f"entry line is {len(line)} characters"
    assert "\n" not in line, "entry must be one line"
    assert line.strip() == line, "entry must not pad with whitespace"
    assert line.endswith("60% confident."), "confidence must stay plain"


def main() -> None:
    validate(LINE)
    path = output_path()
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()

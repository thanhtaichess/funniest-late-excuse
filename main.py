import os
from pathlib import Path

EXCUSE = "I arrived twenty minutes early, assumed I'd got the wrong day, went home, and returned punctually late."


def main() -> None:
    # Gate self-check: exactly one non-empty line of 1-120 characters.
    assert "\n" not in EXCUSE and EXCUSE.strip()
    assert 1 <= len(EXCUSE) <= 120, len(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

import os
import sys
from pathlib import Path

text = "SolventLedger: $18/mo for dry cleaners; I turn solvent-use sheets into monthly variance reports and flag days without a pickup ticket. Investor 69: Just accounting? Me: Yes; 8 test sheets, 3 unmatched days flagged. Investor 82: Boring is the point; the missing ticket is not."


def output_dir() -> Path:
    return Path(os.environ["MAKEFUN_OUTPUT_DIR"] if "MAKEFUN_OUTPUT_DIR" in os.environ else os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    assert 1 <= len(text) <= 280
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()

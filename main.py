"""Copy the bundled contest entry into the requested output directory."""

import os
from pathlib import Path

# Resolve the input beside this script, regardless of the caller's working directory.
source = Path(__file__).resolve().parent / "line.txt"
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)


def write_entry(source: Path, output_dir: Path) -> None:
    """Copy the UTF-8 entry and set its permissions for all users."""
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
    entry_path.chmod(0o644)


write_entry(source, output_dir)

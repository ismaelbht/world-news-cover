"""Write the fixed, reproducible editorial cover to make.fun's output path."""

import os
from pathlib import Path

SOURCE = Path(__file__).with_name("cover.png")
DESTINATION = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"

DESTINATION.write_bytes(SOURCE.read_bytes())
DESTINATION.chmod(0o644)

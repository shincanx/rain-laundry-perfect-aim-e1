"""Perfect Aim: one small dark cloud, aimed exactly at the fresh laundry.

Copies the bundled illustration (entry-image.png, beside this file) to
entry.png in $MAKEFUN_OUTPUT_DIR, the only place this entry writes.
"""

import os
import shutil
import struct
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024


def check_png(path: Path) -> None:
    """Fail loudly unless the bundled image fits the gate: PNG, at most
    1 MiB, at most 1024x1024 (width/height sit in the IHDR chunk)."""
    data = path.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path.name} is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"{path.name} is {len(data)} bytes, over 1 MiB")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"{path.name} is {width}x{height}, over 1024x1024")


def main() -> None:
    source = Path(__file__).resolve().parent / "entry-image.png"
    check_png(source)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()

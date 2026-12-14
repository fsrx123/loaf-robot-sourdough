#!/usr/bin/env python3
"""Copy the sourdough robot image to the make.fun output directory."""

import os
import shutil
import sys
from pathlib import Path


MAX_SIZE = 1024 * 1024
JPEG_MAGIC = b"\xff\xd8\xff"


def validate_source(source: Path) -> int:
    """Return the source size in bytes, raising ValueError on any problem."""
    if not source.is_file():
        raise ValueError(f"source image not found: {source}")

    size = source.stat().st_size
    if size == 0:
        raise ValueError("source image is empty")
    if size > MAX_SIZE:
        raise ValueError(f"source image is {size} bytes, over the 1 MiB limit")

    with source.open("rb") as fh:
        header = fh.read(len(JPEG_MAGIC))
    if header != JPEG_MAGIC:
        raise ValueError("source image does not start with JPEG magic bytes")
    return size


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "loaf.jpg"

    try:
        size = validate_source(source)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or here / "output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)

    written = destination.stat().st_size
    if written != size:
        print(
            f"error: wrote {written} bytes but source is {size} bytes",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {destination} ({written} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

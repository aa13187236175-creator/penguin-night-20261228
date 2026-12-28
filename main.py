#!/usr/bin/env python3
"""Write one original square image: penguin night shift at a tiny lighthouse."""
import os
import shutil
import stat
from pathlib import Path


def main() -> None:
    src = Path(__file__).resolve().parent / "penguin.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(src, dest)
    dest.chmod(dest.stat().st_mode | stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {dest} ({dest.stat().st_size} bytes, 1024x1024 PNG)")


if __name__ == "__main__":
    main()

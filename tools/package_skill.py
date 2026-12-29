#!/usr/bin/env python3
"""Build the installable ZIP, without repository files or local user data."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import argparse

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "skills" / "milk-tea-chibi"
FILES = (
    "SKILL.md",
    "agents/openai.yaml",
    "assets/hero.png",
    "assets/standing.png",
    "assets/sheet.jpg",
    "references/character-note.md",
    "scripts/check_art.py",
)


def build(path):
    path = path.resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        src = PACKAGE / name
        if not src.is_file() or src.resolve() != src:
            raise ValueError(f"Missing file or symbolic link: {name}")
    with ZipFile(path, "x") as z:
        for name in FILES:
            entry = ZipInfo(f"{PACKAGE.name}/{name}", date_time=(2024, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            z.writestr(entry, (PACKAGE / name).read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(path) as z:
        if z.testzip() or len(z.namelist()) != len(FILES):
            raise ValueError("Failed ZIP integrity check")
        for name in FILES:
            if z.read(f"{PACKAGE.name}/{name}") != (PACKAGE / name).read_bytes():
                raise ValueError(f"File mismatch: {name}")
    print(f"Verified {path.name} ({path.stat().st_size:,} bytes, {len(FILES)} files)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Path to a new ZIP file")
    build(parser.parse_args().output)

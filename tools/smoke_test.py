#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["Pillow>=10.3"]
# ///
"""Check sample images and the installable archive. No user files are required."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "milk-tea-chibi"
CHECK = SKILL / "scripts" / "check_art.py"
HERO = SKILL / "assets" / "hero.png"
FRONT = SKILL / "assets" / "standing.png"
SHEET = SKILL / "assets" / "sheet.jpg"
POSES = sorted((ROOT / "examples").glob("0*.png"))


class SmokeTest(unittest.TestCase):
    def command(self, script, *args, status=0):
        proc = subprocess.run([sys.executable, str(script), *map(str, args)],
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                              text=True, encoding="utf-8")
        self.assertEqual(proc.returncode, status, proc.stdout)
        return proc.stdout

    def test_art(self):
        self.assertEqual(len(POSES), 3)
        self.command(CHECK, "--poses", 3, *POSES)
        self.command(CHECK, "--poses", 7, "--max-bytes", 2000000,
                     HERO, FRONT, *POSES, ROOT / "examples/friends.png", ROOT / "examples/vincent.png")
        with Image.open(SHEET) as card:
            self.assertAlmostEqual(card.width / card.height, 0.8, delta=0.01)
            self.assertNotIn("A", card.getbands())

    def test_reject_bad_inputs(self):
        self.command(CHECK, "--cutout", SHEET, status=1)
        self.command(CHECK, "--poses", 3, *POSES[:2], status=2)
        self.command(CHECK, "--poses", 2, HERO, HERO, status=1)
        self.command(CHECK, "--max-bytes", HERO.stat().st_size, HERO, status=1)
        self.command(CHECK, "--cutout", ROOT / "missing-file.png", status=1)

    def test_observed_proportions(self):
        self.command(CHECK, "--landmarks", 46, 455, 839, 1222, FRONT)
        self.command(CHECK, "--landmarks", 45, 412, 713, 1220, FRONT, status=1)
        self.command(CHECK, "--landmarks", 45, 440, 323, 1234, FRONT, status=1)
        self.command(CHECK, "--landmarks", 46, 455, 839, 1222, HERO, FRONT, status=2)

    def test_zip(self):
        with TemporaryDirectory() as tmp:
            zip_a, zip_b = Path(tmp) / "a.zip", Path(tmp) / "b.zip"
            for dest in (zip_a, zip_b):
                self.command(ROOT / "tools/package_skill.py", dest)
            self.assertEqual(zip_a.read_bytes(), zip_b.read_bytes())
            with ZipFile(zip_a) as archive:
                self.assertEqual(len(archive.filelist), 7)
                self.assertIn("milk-tea-chibi/SKILL.md", archive.namelist())
                for entry in archive.namelist():
                    self.assertTrue(entry.startswith("milk-tea-chibi/"))
                    self.assertNotIn("..", Path(entry).parts)
                    self.assertEqual(archive.read(entry), (SKILL.parent / entry).read_bytes())


if __name__ == "__main__":
    unittest.main(verbosity=2)

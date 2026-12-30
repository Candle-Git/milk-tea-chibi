#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["Pillow>=10.3"]
# ///
"""Check sample images and the installable archive. No user files are required."""
import json
from pathlib import Path
import shutil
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

    def test_portrait_examples(self):
        examples = ROOT / "examples"
        self.command(CHECK, "--poses", 3, "--max-bytes", 2000000,
                     examples / "rider.png", examples / "photographer.png", examples / "barista.png")
        self.command(CHECK, "--landmarks", 46, 420, 763, 1219, examples / "barista.png")
        with Image.open(examples / "photographer-sheet.png") as card:
            self.assertEqual(card.format, "PNG")
            self.assertAlmostEqual(card.width / card.height, 0.8, delta=0.01)
            self.assertEqual(card.convert("RGBA").getchannel("A").getextrema(), (255, 255))

    def test_reject_bad_inputs(self):
        self.command(CHECK, "--cutout", SHEET, status=1)
        self.command(CHECK, "--poses", 3, *POSES[:2], status=2)
        self.command(CHECK, "--poses", 2, HERO, HERO, status=1)
        self.command(CHECK, "--max-bytes", HERO.stat().st_size, HERO, status=1)
        self.command(CHECK, "--cutout", ROOT / "missing-file.png", status=1)

    def test_complete_set(self):
        # The bundled sample uses a legacy JPEG sheet. New cards can be PNGs.
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            for path in (HERO, FRONT, SHEET, *POSES):
                shutil.copyfile(path, root / path.name)
            self.command(CHECK, "--full-set", root)
            self.command(CHECK, "--full-set", root, "--max-bytes", 2000000)
            self.command(CHECK, "--full-set", root, "--max-bytes", 100, status=1)
            # Replace a missing role with an unrelated image. Six files still
            # exist but the set must fail, including the missing-card case.
            for path in (HERO, FRONT, SHEET, *POSES):
                moved = root / ("old-" + path.name)
                (root / path.name).rename(moved)
                self.command(CHECK, "--full-set", root, status=1)
                moved.rename(root / path.name)
            (root / SHEET.name).unlink()
            with Image.open(SHEET) as src:
                src.save(root / "sheet.png")
            self.command(CHECK, "--full-set", root)
            # A note or preview is not a substitute for an actual sheet or pose.
            (root / "character.md").write_text("Example", encoding="utf-8")
            shutil.copyfile(POSES[0], root / "01-another.png")
            self.command(CHECK, "--full-set", root, status=1)
            (root / "01-another.png").unlink()
            shutil.copyfile(SHEET, root / "sheet.jpg")
            self.command(CHECK, "--full-set", root, status=1)
            (root / "sheet.jpg").unlink()
            shutil.copyfile(HERO, root / POSES[-1].name)
            self.command(CHECK, "--full-set", root, status=1)

    def test_full_set_bad_card(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            for path in (HERO, FRONT, *POSES):
                shutil.copyfile(path, root / path.name)
            for mode, size in (("RGBA", (80, 100)), ("RGB", (100, 80))):
                with Image.new(mode, size) as invalid:
                    invalid.save(root / "sheet.png")
                self.command(CHECK, "--full-set", root, status=1)
            shutil.copyfile(SHEET, root / "sheet.png")
            self.command(CHECK, "--full-set", root, status=1)
            (root / "sheet.png").write_bytes(b"not an image")
            self.command(CHECK, "--full-set", root, status=1)

    def test_full_set_cli(self):
        self.command(CHECK, status=2)
        self.command(CHECK, "--full-set", ROOT / "missing-folder", status=1)
        self.command(CHECK, "--full-set", HERO, status=1)
        self.command(CHECK, "--full-set", ROOT, HERO, status=2)
        self.command(CHECK, "--full-set", ROOT, "--poses", 3, status=2)
        self.command(CHECK, "--full-set", ROOT, "--landmarks", 1, 2, 3, 4, status=2)

    def test_observed_proportions(self):
        self.command(CHECK, "--landmarks", 50, 442, 773, 1217, FRONT)
        self.command(CHECK, "--landmarks", 46, 455, 839, 1222, FRONT, status=1)
        self.command(CHECK, "--landmarks", 40, 370, 650, 1040, FRONT)
        self.command(CHECK, "--landmarks", 40, 390, 650, 1040, FRONT)
        self.command(CHECK, "--landmarks", 40, 391, 650, 1040, FRONT, status=1)
        self.command(CHECK, "--landmarks", 45, 440, 323, 1234, FRONT, status=1)
        self.command(CHECK, "--landmarks", 50, 442, 773, 1217, HERO, FRONT, status=2)

    def comparison_set(self):
        # A deliberately different 40/30/30 front tests relative comparison.
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        points = {
            "standing.png": [25, 125, 200, 275],
            "hero.png": [50, 250, 400, 550],
            "01-sit.png": [12, 62],
            "02-wave.png": [25, 125, 200, 275],
            "03-read.png": [25, 125, 200, 275],
            "sheet.png": [50, 90, 120, 150],
        }
        for i, name in enumerate(points):
            if name == "sheet.png":
                with Image.new("RGB", (160, 200), "white") as card:
                    card.save(root / name)
                continue
            side = {"hero.png": 600, "01-sit.png": 150}.get(name, 300)
            with Image.new("RGBA", (side, side)) as sticker:
                sticker.paste((20 * i, 80, 60, 255), (10, 10, side - 10, side - 10))
                sticker.save(root / name)
        return root, points

    def compare(self, root, points, status=0):
        path = root / "points.json"
        raw = points if isinstance(points, str) else json.dumps(points)
        path.write_text(raw, encoding="utf-8")
        output = self.command(CHECK, "--full-set", root, "--compare", path, status=status)
        self.assertNotIn("Traceback", output)
        return output

    def test_compare_scale_and_seated(self):
        root, points = self.comparison_set()
        output = self.compare(root, points)
        self.assertIn("两点检查", output)
        self.assertIn("40.0% / 30.0% / 30.0%", output)
        # 53/150 is exactly 6% larger than the front's 100/300.
        for chin, status in ((65, 0), (66, 1), (58, 1)):
            with self.subTest(chin=chin):
                points["01-sit.png"] = [12, chin]
                output = self.compare(root, points, status)
                if status:
                    self.assertIn("01-sit.png 画幅", output)

    def test_compare_sections(self):
        root, points = self.comparison_set()
        # Only the internal proportions matter for the smaller card portrait.
        points["sheet.png"] = [50, 92, 119, 150]  # +2, -3, +1 at the limits
        self.compare(root, points)
        points["sheet.png"] = [50, 93, 120, 150]
        points["02-wave.png"] = [25, 125, 210, 275]
        output = self.compare(root, points, status=1)
        self.assertIn("sheet.png 头占比", output)
        self.assertIn("02-wave.png 上身占比", output)
        self.assertIn("02-wave.png 下身占比", output)

    def test_compare_bad_input(self):
        root, points = self.comparison_set()
        path = root / "points.json"
        self.command(CHECK, "--compare", path, FRONT, status=2)
        self.command(CHECK, "--full-set", root, "--compare", path, "--poses", 3, status=2)
        self.command(CHECK, "--full-set", root, "--compare", path, status=1)
        for name, coords in (("standing.png", [25, 125]), ("sheet.png", [50, 90]),
                             ("01-sit.png", [12, 12]), ("01-sit.png", [101, 151]),
                             ("01-sit.png", [True, 51]), ("01-sit.png", [12, 62.0]),
                             ("hero.png", [50, 250, 200, 550])):
            with self.subTest(name=name, coords=coords):
                output = self.compare(root, {**points, name: coords}, status=1)
                self.assertIn(name + " 坐标", output)
        raw = json.dumps(points)
        for label, invalid in (("syntax", "{"), ("oversize", raw + " " * 65536),
                               ("wrong name", raw.replace("sheet.png", "sheet.jpg")),
                               ("duplicate", '{"01-sit.png":[12,62],' + raw[1:])):
            with self.subTest(label=label):
                self.assertIn("无法比较比例", self.compare(root, invalid, status=1))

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

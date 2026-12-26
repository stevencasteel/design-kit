"""Run from the repository root: python3 -m unittest discover tests. Skipped without pillow and numpy."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "pipeline"))

try:
    import numpy as np
    from PIL import Image, ImageFilter
except ImportError:
    raise unittest.SkipTest("needs pillow and numpy")

import diff
import plane
import sheet


def run(tool, *args):
    printed = io.StringIO()
    with contextlib.redirect_stdout(printed):
        tool.main([str(arg) for arg in args])
    return printed.getvalue()


def noise(width, height, seed):
    pixels = (np.random.default_rng(seed).random((height, width)) * 255).astype(np.uint8)
    blurred = np.asarray(Image.fromarray(pixels).filter(ImageFilter.GaussianBlur(2)), float)
    return Image.fromarray(((blurred - blurred.min()) / np.ptp(blurred) * 255).astype(np.uint8)).convert("RGB")


class PipelineTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dir = Path(folder.name)
        self.picture = self.dir / "picture.png"
        noise(600, 400, 1).save(self.picture)

    def test_same_picture_scores_zero_and_writes_the_crop(self):
        printed = run(diff, self.picture, self.picture, self.dir / "out", "C4:D5")
        self.assertTrue(printed.startswith("all 0.0\n"))
        self.assertEqual({p.name for p in (self.dir / "out").iterdir()}, {"map.png", "lines.png", "scores.txt", "C4-D5.png"})

    def test_bad_cells_and_settings_are_explained(self):
        for cells in ("Z9", "B0", "C4:B3"):
            with self.subTest(cells=cells), self.assertRaisesRegex(SystemExit, "should"):
                diff.parse_cells(cells)
        with self.assertRaisesRegex(SystemExit, "horizon,eye"):
            plane.parse_settings("300")

    def test_grid_keeps_the_canvas_size(self):
        run(plane, self.picture, self.dir / "grid.png", "300,5,1100,20")
        self.assertEqual(Image.open(self.dir / "grid.png").size, (1536, 1024))

    def test_sheet_flags_only_the_map_that_does_not_fit(self):
        noise(400, 200, 1).save(self.dir / "color.png")
        noise(400, 200, 2).save(self.dir / "other.png")
        settings = dict(color="color.png", height="color.png", roughness="other.png", columns=2, size=128,
                        squares=[{"name": "wood"}, {"name": "brass", "metal": 1, "scratched": True}])
        (self.dir / "sheet.json").write_text(json.dumps(settings))
        printed = run(sheet, self.dir / "sheet.json")
        self.assertEqual(printed.count("ROUGHNESS DOES NOT FIT"), 2)
        self.assertNotIn("HEIGHT DOES NOT FIT", printed)
        self.assertEqual(Image.open(self.dir / "maps" / "brass-n.jpg").size, (128, 128))
        self.assertGreater(np.asarray(Image.open(self.dir / "maps" / "brass-m.jpg"))[..., 2].mean(), 250)


if __name__ == "__main__":
    unittest.main()

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from pipeline import (amdahl, efficiency, list_images, parallel_fraction,
                      process_image, run_parallel, run_serial, speedup)

HERE = Path(__file__).parent


def make_images(folder, n=4):
    for i in range(n):
        Image.new("RGB", (64, 64), (i * 60, 100, 200 - i * 40)).save(Path(folder) / f"img_{i}.png")
    (Path(folder) / "notes.txt").write_text("not an image")


class PipelineTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        make_images(self.dir)

    def tearDown(self):
        self.tmp.cleanup()

    def test_list_images_skips_non_images(self):
        self.assertEqual(len(list_images(self.dir)), 4)

    def test_process_image_creates_output(self):
        out_dir = self.dir / "out"
        self.assertFalse(out_dir.exists())
        out = process_image(list_images(self.dir)[0], out_dir)
        self.assertTrue(Path(out).exists())
        with Image.open(out) as img:
            self.assertEqual(img.mode, "L")

    def test_parallel_matches_serial(self):
        paths = list_images(self.dir)
        run_serial(paths, self.dir / "s")
        run_parallel(paths, 2, self.dir / "p")
        for path in paths:
            name = Path(path).stem + ".png"
            self.assertEqual((self.dir / "s" / name).read_bytes(), (self.dir / "p" / name).read_bytes())

    def test_metrics(self):
        self.assertEqual(speedup(10, 4), 2.5)
        self.assertEqual(efficiency(2.5, 4), 0.625)
        self.assertAlmostEqual(amdahl(0.8, 4), 2.5)
        self.assertAlmostEqual(parallel_fraction(2.5, 4), 0.8)


class GetImagesTest(unittest.TestCase):
    def test_download_skips_existing(self):
        from get_images import download
        calls = []

        def fake_fetch(url, path):
            calls.append(url)
            Path(path).write_bytes(b"x")

        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(download(3, tmp, fake_fetch), 3)
            self.assertEqual(download(3, tmp, fake_fetch), 0)
        self.assertEqual(len(calls), 3)


class MainTest(unittest.TestCase):
    def test_main_empty_folder_exits_1(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = subprocess.run([sys.executable, str(HERE / "main.py"), "--images", tmp],
                               capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        self.assertIn("get_images.py", r.stdout)


if __name__ == "__main__":
    unittest.main()

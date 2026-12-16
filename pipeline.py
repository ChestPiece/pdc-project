"""Core of the project: the image filter, serial and parallel runners, and the metrics."""
import time
from functools import partial
from multiprocessing import Pool
from pathlib import Path

from PIL import Image, ImageFilter

IMAGE_TYPES = {".jpg", ".jpeg", ".png", ".bmp"}


def list_images(folder):
    """All image files in a folder, sorted by name. Other files are ignored."""
    folder = Path(folder)
    if not folder.is_dir():
        return []
    return sorted(str(p) for p in folder.iterdir() if p.suffix.lower() in IMAGE_TYPES)


def process_image(path, out_dir="output"):
    """Grayscale, Gaussian blur, edge detection. Saves a PNG and returns its path."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    with Image.open(path) as src:
        img = src.convert("L")
    img = img.filter(ImageFilter.GaussianBlur(2)).filter(ImageFilter.FIND_EDGES)
    out = out_dir / (Path(path).stem + ".png")
    img.save(out)
    return str(out)


def run_serial(paths, out_dir="output"):
    """Process every image one after another. Returns seconds taken."""
    start = time.perf_counter()
    for path in paths:
        process_image(path, out_dir)
    return time.perf_counter() - start


def run_parallel(paths, p, out_dir="output"):
    """Process the images with a pool of p worker processes. Returns seconds taken."""
    start = time.perf_counter()
    with Pool(p) as pool:
        pool.map(partial(process_image, out_dir=out_dir), paths)
    return time.perf_counter() - start


def speedup(ts, tp):
    return ts / tp


def efficiency(s, p):
    return s / p


def amdahl(f, p):
    """Amdahl's law: predicted speedup when a fraction f of the work runs in parallel."""
    return 1 / ((1 - f) + f / p)


def parallel_fraction(s, p):
    """Inverse of Amdahl's law: the parallel fraction f that explains a measured speedup s on p workers."""
    return (1 - 1 / s) / (1 - 1 / p)

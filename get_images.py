"""Download the image dataset (free photos from picsum.photos) into images/.

Usage: python get_images.py [--count 150]
"""
import argparse
import urllib.request
from pathlib import Path

URL = "https://picsum.photos/1024/768?random={}"


def download(count=150, folder="images", fetch=urllib.request.urlretrieve):
    """Download `count` images. Files already present are skipped. Returns how many were downloaded."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    new = 0
    for i in range(count):
        path = folder / f"img_{i:03d}.jpg"
        if path.exists():
            continue
        fetch(URL.format(i), str(path))
        new += 1
        if new % 10 == 0:
            print(f"  downloaded {new} images")
    return new


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download the image dataset.")
    parser.add_argument("--count", type=int, default=150, help="number of images (default 150)")
    parser.add_argument("--folder", default="images", help="where to save them (default images/)")
    args = parser.parse_args()
    new = download(args.count, args.folder)
    print(f"Done: {new} new images, {args.count - new} already present, in {args.folder}/")

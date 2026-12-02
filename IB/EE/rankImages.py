import argparse
import csv
import math
import sys
from pathlib import Path

import cv2
import numpy as np


WIDTH, HEIGHT = 768, 512
PAYLOADS = [0.05, 0.20, 0.40, 0.60, 0.80, 1.00]
EXCLUDE_BORDER = True
BASE_DIR = Path(__file__).resolve().parent


def find_pngs(folder):
    paths = sorted(p for p in folder.iterdir() if p.is_file() and p.suffix.lower() == ".png")
    if not paths: sys.exit(f"No PNG files found in {folder}")
    return paths


def load_image(path):
    img = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if img is None: sys.exit(f"Could not read {path}")

    if img.shape[:2] != (HEIGHT, WIDTH): sys.exit(f"{path.name}: expected {WIDTH}x{HEIGHT}, got {img.shape[1]}x{img.shape[0]}")

    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


def sobel_magnitude(gray):
    gx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    gy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
    return np.sqrt(gx**2 + gy**2)


def spatial_information(magnitude, rows=None):
    rows = magnitude.shape[0] if rows is None else rows
    region = magnitude[:rows, :]

    if EXCLUDE_BORDER:
        region = region[1:, 1:-1]
        if rows == magnitude.shape[0]: region = region[:-1, :]

    return float(np.std(region, ddof=0))


def run_self_test():
    global EXCLUDE_BORDER

    flat = np.full((8, 8), 128, dtype=np.uint8)
    half = np.zeros((8, 8), dtype=np.uint8)
    half[:, 4:] = 255

    assert spatial_information(sobel_magnitude(flat)) == 0
    assert spatial_information(sobel_magnitude(half)) > 0

    test = np.zeros((8, 8), dtype=np.float64)
    test[3, 1:-1] = 10
    assert spatial_information(test, rows=4) > 0

    test = np.zeros((8, 8), dtype=np.float64)
    test[0, :] = 100
    EXCLUDE_BORDER = True
    with_border = spatial_information(test)
    EXCLUDE_BORDER = False
    without_border = spatial_information(test)
    assert with_border != without_border

    EXCLUDE_BORDER = True
    print("Self-test passed.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", nargs="?")
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()

    if args.test:
        run_self_test()
        return

    if not args.folder: parser.error("Image folder is required")

    folder = Path(args.folder)
    if not folder.is_absolute(): folder = BASE_DIR / folder
    if not folder.is_dir(): sys.exit(f"Folder does not exist: {folder}")

    results = []
    scores = []

    for path in find_pngs(folder):
        magnitude = sobel_magnitude(load_image(path))
        si_full = spatial_information(magnitude)
        scores.append((path.name, si_full))

        for payload in PAYLOADS:
            rows = math.ceil(payload * HEIGHT)
            results.append({"image": path.name, "payload": payload, "region_rows": rows, "si_region": spatial_information(magnitude, rows), "si_full": si_full})

    output = BASE_DIR / "results.csv"

    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["image", "payload", "region_rows", "si_region", "si_full"])
        writer.writeheader()
        writer.writerows(results)

    print(f"Results saved to {output}")
    print("\nImages sorted by SI (smoothest first):")

    for name, score in sorted(scores, key=lambda x: x[1]):
        print(f"{name}: {score:.6f}")


if __name__ == "__main__":
    main()
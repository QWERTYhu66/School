#!/usr/bin/env python3
# EE pilot: sequential vs random vs edge-adaptive LSB replacement.
# Usage: python3 ee_pilot.py covers/     Needs: numpy pillow scipy scikit-image
import sys, os, glob, csv
import numpy as np
from PIL import Image
from scipy import ndimage, stats
from skimage.metrics import structural_similarity

PAYLOADS = [0.10, 0.40]  # fraction of colour samples carrying one bit
METHODS = ["sequential", "random", "edge"]
KEY, SEED = 1, 2026

def order(img, method):
    if method == "sequential": return np.arange(img.size)
    if method == "random": return np.random.default_rng(KEY).permutation(img.size)
    up = (img & 0xFE).astype(np.int64)  # ignore the LSB so the receiver gets the same edge map
    g = np.stack([ndimage.sobel(up[:, :, c], axis=0) ** 2 + ndimage.sobel(up[:, :, c], axis=1) ** 2 for c in range(3)], axis=2)
    return np.argsort(-g.ravel(), kind="stable")  # strongest edges first

def embed(cover, bits, method):
    flat, idx = cover.ravel().copy(), order(cover, method)[:bits.size]
    flat[idx] = (flat[idx] & 0xFE) | bits
    return flat.reshape(cover.shape)

def extract(stego, n, method): return stego.ravel()[order(stego, method)[:n]] & 1

def psnr(a, b): return 10 * np.log10(255 ** 2 / np.mean((a.astype(float) - b.astype(float)) ** 2))

def chi_p(s):  # chance that pairs (2k, 2k+1) were equalised; near 1 = suspicious
    h = np.bincount(s, minlength=256).astype(float)
    even, exp = h[0::2], (h[0::2] + h[1::2]) / 2
    k = exp >= 5
    if k.sum() < 2: return 0.0
    return stats.chi2.sf(np.sum((even[k] - exp[k]) ** 2 / exp[k]), k.sum() - 1)

def chi_len(img, steps=100):  # largest prefix of the image the attack still flags
    f = img.ravel()
    return max([i / steps for i in range(1, steps + 1) if chi_p(f[:f.size * i // steps]) > 0.95], default=0.0)

def rs_diff(g):  # (R - S) for mask [0,1,1,0] and for its negative
    noise = lambda x: np.abs(np.diff(x, axis=1)).sum(axis=1)
    pos, neg = g.copy(), g.copy()
    pos[:, 1:3] ^= 1                          # 0<->1, 2<->3 ...
    neg[:, 1:3] = ((neg[:, 1:3] + 1) ^ 1) - 1  # -1<->0, 1<->2 ...
    f0, fp, fn = noise(g), noise(pos), noise(neg)
    return float((fp > f0).sum()) - (fp < f0).sum(), float((fn > f0).sum()) - (fn < f0).sum()

def rs_est(img):  # estimated fraction of samples carrying message bits
    w = img.shape[1] // 4 * 4
    g = np.concatenate([img[:, :w, c].reshape(-1, 4) for c in range(3)]).astype(np.int64)
    (d0, dn0), (d1, dn1) = rs_diff(g), rs_diff(g ^ 1)
    z = np.roots([2 * (d1 + d0), dn0 - dn1 - d1 - 3 * d0, d0 - dn0])
    z = z[np.isreal(z)].real
    if z.size == 0: return float("nan")
    z = z[np.argmin(np.abs(z))]
    return z / (z - 0.5)

def main(folder):
    paths = sorted(glob.glob(os.path.join(folder, "*.png")))
    if not paths: sys.exit(f"no PNG files in {folder}")
    rng, rows = np.random.default_rng(SEED), []
    for path in paths:
        name, cover = os.path.basename(path), np.array(Image.open(path).convert("RGB"))
        rows.append([name, 0.0, "cover", float("inf"), 1.0, chi_len(cover), rs_est(cover)])
        for p in PAYLOADS:
            bits = rng.integers(0, 2, int(p * cover.size), dtype=np.uint8)  # same bits for every method
            for m in METHODS:
                stego = embed(cover, bits, m)
                assert np.array_equal(extract(stego, bits.size, m), bits), "extraction failed"
                rows.append([name, p, m, psnr(cover, stego), structural_similarity(cover, stego, channel_axis=2, data_range=255), chi_len(stego), rs_est(stego)])
        print("done:", name)
    with open("results.csv", "w", newline="") as f:
        csv.writer(f).writerows([["image", "payload", "method", "psnr_db", "ssim", "chi_len", "rs_est"]] + rows)
    print(f"\nMeans over {len(paths)} images\npayload     method  PSNR dB     SSIM  chi_len   rs_est")
    for p, m in [(0.0, "cover")] + [(p, m) for p in PAYLOADS for m in METHODS]:
        v = np.nanmean(np.array([r[3:] for r in rows if r[1] == p and r[2] == m], dtype=float), axis=0)
        print(f"{p:>7.2f} {m:>10} {v[0]:>8.2f} {v[1]:>8.5f} {v[2]:>8.2f} {v[3]:>8.3f}")

if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else "covers")
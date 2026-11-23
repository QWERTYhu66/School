"""
Spatial Information (SI) - ITU-T P.910 Standard

1. Sobel Directional Gradients (3x3 convolution kernels):
   Gx = [[-1, 0, +1],      Gy = [[-1, -2, -1],
         [-2, 0, +2],            [ 0,  0,  0],
         [-1, 0, +1]] * I        [+1, +2, +1]] * I

2. Edge Gradient Magnitude at pixel (x, y):
   G(x, y) = sqrt( Gx(x, y)^2 + Gy(x, y)^2 )

3. Spatial Information (Standard Deviation across all N pixels):
   SI = sqrt( (1 / N) * sum( (G(x, y) - mu_G)^2 ) )
   where mu_G = (1 / N) * sum( G(x, y) )
"""

import glob
import os
import cv2
import numpy as np

def calculate_spatial_information(image_path):
    # 1. Load image in grayscale
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    assert img is not None, f"Failed to load {image_path}"
    
    # 2. Compute horizontal (Gx) and vertical (Gy) pixel changes
    gx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
    gy = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)
    
    # 3. Calculate gradient magnitude and take standard deviation (SI)
    magnitude = np.sqrt(gx**2 + gy**2)
    si_score = float(np.std(magnitude))
    return si_score

# Rank all Kodak PNGs in your images/ folder
results = []
for path in sorted(glob.glob("images/*.png")):
    score = calculate_spatial_information(path)
    results.append((os.path.basename(path), score))

# Sort from lowest complexity (smoothest) to highest complexity (most textured)
results.sort(key=lambda x: x[1])

print(f"{'Image':<15} | {'Spatial Information (SI)':<25}")
print("-" * 42)
for name, si in results:
    print(f"{name:<15} | {si:.2f}")

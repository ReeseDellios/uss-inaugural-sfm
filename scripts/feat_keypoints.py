"""Count keypoints in AliceVision .feat files (one 'x y scale orientation' line each).
Usage: python feat_keypoints.py data/meshroom/features/*.feat
"""
import sys
for p in sys.argv[1:]:
    with open(p) as f:
        n = sum(1 for line in f if line.strip())
    print(f"{p}: {n:,} keypoints")

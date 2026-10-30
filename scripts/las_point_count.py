"""Read the point count from a LAS 1.2 header (no dependencies).
Usage: python las_point_count.py path/to/file.las
"""
import struct, sys
with open(sys.argv[1], "rb") as f:
    assert f.read(4) == b"LASF", "not a LAS file"
    f.seek(107)  # legacy number-of-point-records field (LAS <= 1.3)
    print(f"{struct.unpack('<I', f.read(4))[0]:,} points")

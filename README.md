# USS Inaugural: Pix4D vs. Meshroom SfM Pipeline Comparison

Graduate photogrammetry final project comparing a commercial (Pix4D) and an open-source (Meshroom 2025.1.0 / AliceVision) Structure-from-Motion pipeline on the USS Inaugural, a WWII minesweeper beached on the Mississippi River in St. Louis since the 1993 flood.

## Data
- 471 images from a DJI Mini 4K over two flights (264 in Nov 2025, 207 in Mar 2026)
- No ground control points (GCPs)

## Key findings so far
| Metric | Pix4D | Meshroom |
|---|---|---|
| Mean reprojection error | 0.181 px | 0.883 px (about 4.9x higher) |
| Total 2D observations | ~3.46 M | ~3.43 M |
| GSD | 1.13 cm | 1.13 cm (set by the imagery, not the software) |
| Keypoints per image | n/a | 20,000 (DSP-SIFT cap) |
| Dense cloud | 9,358,785 points | pending |

Without GCPs, absolute accuracy cannot be established (e.g. 71 m Z RMS in Pix4D).

## Layout
- `data/` small outputs; large files documented in `data/README.md`
- `scripts/` helpers for LAS point count, keypoint count, per-image observation stats
- `docs/` presentation
- `figures/` screenshots from both pipelines

## Status
- [x] Class presentation
- [ ] CloudCompare cloud-to-cloud analysis
- [ ] Written report (due May 5)

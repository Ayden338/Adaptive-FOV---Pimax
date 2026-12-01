# Development history

## 1.3 RC5 — 1 December 2026

- Added adjustable protected height (60–100%), vertical position and vertical feather for fixed focus comparisons.
- Added quadratic and cubic peripheral compression selection, horizontal feather control, and matching focus reconstruction through the blend.
- Added fixed gaze comparison mode, predicted pixel and illustrative RGBA8 colour memory figures, and configuration recovery suggestions.
- Added sustained sampled-submission and practice-confirmation checks before saving a profile.
- Windows and D3D12 WARP test evidence is recorded; RTX 5080 frame times, improvement over RC3 and headset clarity at the new settings remain to be measured.

[RC5 release](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/tag/V1.3-RC5) · [Package review](RC5_REVIEW.md).

## 1.3 RC3 — 30 November 2026

- Calibrated discrete FOV, centre and outer-scale choices (100–179°, 10–100°, 10–100%).
- Native pixel-grid alignment checks and focus-dependent outer-scale minimum, including rounded height allocation checks.
- Cached layout calculations, unique per-launch calibration and trial IDs, and workspace launch locking.
- Practice confirmation after two accepted coverage reports and manual visual inspection; saved profile restoration.
- Optional GPU replay timings and improved diagnostics.
- Updated layer DLL, unchanged launcher EXE. The underlying engine receipt remains 1.2-rc.
- Independent offline package checks completed; real headset tests and performance improvements remain unverified.

See [RC3 package review](RC3_REVIEW.md). [Release page published](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/tag/V1.3-RC3); [Windows ZIP available](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/download/V1.3-RC3/AdaptiveFOV-1.3-RC3-Pimax.zip); checksum verified.

## 1.2 RC — FixedCoverage / horizontal gaze warp package

Based on the supplied local Windows package and build receipt.

- Configurable virtual target, protected centre and outer render scale.
- Automatic per-launch native calibration and profile generation.
- Fixed or horizontal gaze-following warp; total virtual coverage intended to remain fixed during gaze shifts.
- Portable settings interface, launch controls, optional Pimax Play registration and removal.
- Executable, binary and source receipt validation.
- Low-resolution outer-image fallback for missed focus frames.

Developer-reported working configuration: 155° target / 60° centre / 40% outer scale, 93% game resolution. Known issue: some changes in resolution or focus/peripheral configuration have led to fallback.

The package reports version 1.2-rc, revision full-outer-configurable, upstream commit 4aed39bcce6171851a039a7ff29c2e6096a1cde3, 83 integrated tests and 9 portable tests. These are receipt metadata, not independently rerun results.

## Earlier development

Initial prototypes explored nonlinear angular mapping and native sampling protection. Later prototypes integrated independent focus and outer rendering through Sim-QVFR. This history is not a claim that every version was hardware-validated.

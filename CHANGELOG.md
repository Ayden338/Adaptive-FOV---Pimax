# Development history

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

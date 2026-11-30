# AdaptiveFOV 1.3 RC3 — proposed pre-release notes

Published tag: [V1.3-RC3](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/tag/V1.3-RC3)

Experimental Windows test package for native Pimax OpenXR and Assetto Corsa EVO.

- Calibrated allowable values for virtual FOV, protected centre and outer scale.
- Improved fixed-coverage pixel-grid alignment and replay-height validation.
- Fresh native calibration, trial evidence and last-good profile confirmation.
- Optional GPU replay timings for performance comparisons.

Start with 145° / 60° / 40%, gaze on, or use the 155° / 40° / 40% fixed reference if permitted by calibration. No guaranteed performance increase or universal compatibility. Read the [quick start](QUICK_START.md) and [RC3 review](RC3_REVIEW.md).

Original supplied ZIP SHA-256: cf8a8043a6c6273a9c20d69acd70da2dadb222e83975c21be5e12487f7f615c7. Verify redistribution and clear local paths before uploading a public package; if repackaged, publish its new checksum. The [Windows ZIP](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/download/V1.3-RC3/AdaptiveFOV-1.3-RC3-Pimax.zip) is now attached and its GitHub-reported digest matches the original supplied ZIP. The GitHub release description remains empty and the pre-release flag is unset. Preserve all notices; complete modified C++ source remains pending.

---

# AdaptiveFOV Pimax FixedCoverage RC — proposed release notes

Suggested tag: v1.2-RC
Release type: experimental pre-release

AdaptiveFOV expands virtual horizontal scene coverage by progressively compressing the peripheral image within the existing optical field of view. This release candidate provides adjustable virtual FOV, protected centre, outer render scale, optional horizontal gaze tracking and launch-time calibration.

Initial developer testing: Pimax Crystal Super 57 PPD, RTX 5080, Assetto Corsa EVO, native Pimax OpenXR. Reported working configuration: 155° / 60° / 40%, game resolution 93%. These are observations, not universal compatibility or performance guarantees.

Read the Quick Start, Troubleshooting, Compatibility and Third Party Notices documents before use. Begin seated, stationary and offline. Stop on discomfort, double vision or unstable imagery.

The owner has published a ZIP link in the [V1.2-RC release description](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/tag/V1.2-RC). It is not currently listed as a formal release asset. Before attaching a public release asset, complete the redistribution and privacy checks in RELEASE_AUDIT.md. Preserve the full licence bundle, use the sanitised distribution package and publish its actual SHA-256 checksum. The complete modified native source is still pending.

Built upon Sim-QVFR by Williem3. Applicable upstream and third-party terms remain in force.

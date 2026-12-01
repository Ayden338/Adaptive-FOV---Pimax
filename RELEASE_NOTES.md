# AdaptiveFOV 1.3 RC5 — Windows practice release

[Release page](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/tag/V1.3-RC5) · [Windows ZIP](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/download/V1.3-RC5/AdaptiveFOV-RC5-Pimax-Windows.zip)

RC5 adds adjustable protected height and vertical position, independent horizontal and vertical feather, quadratic or cubic geometric compression, fixed or horizontal gaze focus, and configuration recovery suggestions. It retains the two-pass renderer. The protected band is intended to retain native detail; the surrounding image uses one outer render scale.

For the first comparison use 150° virtual FOV, 40° protected width, 30% outer scale and fixed gaze. Compare 100% protected height at zero position with a separate 60% height and 10% vertical feather run. Use the same car, track, weather, camera and Pimax settings. See the [quick start](QUICK_START.md) before launching.

The settings panel's pixel and RGBA8 colour memory figures are estimates. Actual GPU memory, frame pacing and optional replay GPU timing come from the live log. Windows and D3D12 WARP tests were recorded for this build; RTX 5080 performance, performance against RC3, and headset clarity at the new settings still require measurement.

Windows ZIP SHA-256: `28e4f3d6e8a1e132c76de651565473904807117c6bf5ac988d98760ba405133f` (15,304,087 bytes). [RC5 package review](RC5_REVIEW.md) records the local archive check and scope. The complete modified native source is not yet published in this repository. Retain all licence notices.

Experimental stationary, offline diagnostic build for native Pimax OpenXR and a supported Assetto Corsa EVO executable. Stop on discomfort or unstable imagery.

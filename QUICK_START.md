# Quick start — 1.3 RC3 and earlier FixedCoverage RC

> RC3 is the latest supplied package. Its [release page](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/tag/V1.3-RC3) is published with the [Windows ZIP](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/download/V1.3-RC3/AdaptiveFOV-1.3-RC3-Pimax.zip). Its SHA-256 matches the reviewed archive. The earlier 1.2 package remains available. The owner has linked the Windows ZIP on the [release page](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/tag/V1.2-RC); its published bytes have not been independently verified. Do not download arbitrary DLLs claiming to be AdaptiveFOV.

## Requirements

- Windows, Python 3 with Tk, Steam and Pimax Play.
- Native Pimax OpenXR selected as the active runtime.
- The supported Assetto Corsa EVO executable. Run.ps1 verifies its SHA-256 and refuses unknown builds.
- Existing compatible OpenXR layers. The current expanded launcher checks the exact order: Sim-QVFR, MLEDOUR FOV crop, DIENERTECH VectorXR, runtime. Do not assume another layer arrangement is compatible.

## Installation

1. Extract the complete package into a writable folder.
2. Start Steam and Pimax Play. Close EVO.
3. Open `Adaptive FOV Settings.cmd` as a standard Windows user.
4. RC3 recommends starting at 145° / 60° / 40% with horizontal gaze checked. The Load saved reference button selects 155° / 40° / 40% with gaze off. The earlier 1.2 developer-reported preset was 155° / 60° / 40% at 93% resolution. Use measured allowed choices, not universal presets.
5. Select **Launch EVO with Adaptive FOV**. Wait for the native calibration scene to become stable. The launcher attempts to close that session and then relaunch with the calculated profile; if prompted, close the calibration window normally.
6. Test seated, stationary and offline. Compare both eyes, central text and track detail, then small head movements. Stop on any discomfort, double vision or unstable image.
7. In RC3, keep the settings panel open and confirm the profile only after both eyes, dash lettering, additional scenery and opposite mirror look correct. Two accepted coverage reports are required but do not establish image quality.
8. Close EVO before adjusting target, protected centre, outer scale, eye-gaze mode or headset/game resolution. Relaunch to calibrate again.

For timings, use the same track, car, weather, camera, crop and Pimax settings. Enable Record GPU replay timings on a separate repeat; retain sanitised session logs and trial JSON. See [RC3 review](RC3_REVIEW.md).

## Optional Pimax Play switch

With EVO closed, run `Register with Pimax.cmd` as administrator. This copies the layer into Program Files and registers an implicit OpenXR API layer in the Windows registry. Reopen the Pimax Play OpenXR API Layers panel and look for Adaptive FOV for EVO. Use the portable settings app to launch the game. If the entry is unavailable, use the portable controls without registration. The integration still requires local verification.

## Return to normal

Use **Launch EVO with Adaptive FOV off** or a normal Steam VR launch. If registered, use `Remove Pimax registration.cmd` as administrator before deleting the extracted folder. Do not edit the game's executable or bypass compatibility checks.

See [Troubleshooting](TROUBLESHOOTING.md) and [Compatibility](COMPATIBILITY.md).

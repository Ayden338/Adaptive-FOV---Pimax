# Quick start — AdaptiveFOV 1.3 RC5

[Download the Windows ZIP](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/download/V1.3-RC5/AdaptiveFOV-RC5-Pimax-Windows.zip) · [Release page](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/tag/V1.3-RC5) · [RC5 review](RC5_REVIEW.md)

## Requirements

- Windows x64 with Python 3 and Tk, Steam and Pimax Play.
- Native Pimax OpenXR and the supported Assetto Corsa EVO executable. The launcher checks the executable hash and refuses unknown builds.
- A new writable extraction folder. Keep the supplied licence files with the build.

## First RC5 comparison

1. Extract the ZIP into a new writable folder. Start Steam and Pimax Play, then close EVO.
2. Open `Adaptive FOV Settings.cmd`. Existing Pimax registration can remain the enable switch.
3. Select **Check EVO compatibility**, then **Capture native calibration**. After the measurement appears, close the native session.
4. Start with 150° virtual FOV, 40° protected width, 30% outer scale and **fixed gaze**. Select 100% protected height at zero vertical position for the RC4 or RC3 reference comparison.
5. Launch from the settings panel. Keep the same car, track, weather, camera and Pimax settings for comparisons.
6. In a separate launch, change only protected height to 60% with 10% vertical feather. A positive vertical position moves the focus upwards. At full height the position control is disabled.
7. For eye tracking, enable horizontal gaze and test halfway and fully to each edge. Check the object under fixation, mirrors, fine fences and dash text in both eyes. The 155° / 40° / 40% fixed reference is in the panel.
8. Test 93% and 100% game resolution in separate launches. Retain the matching trial JSON and session log, sanitising them before sharing.

After a rejected configuration, the panel requires six consecutive successful sampled submissions and your visual confirmation before saving. Use **Suggest a valid configuration** to review proposed changes before applying them. If failures persist, exit EVO and use the stock launch or recalibrate.

## Return to normal

Use the settings panel's Adaptive FOV off or a normal Steam launch. If you registered the layer with Pimax, run `Remove Pimax registration.cmd` as administrator before deleting the extracted folder. Do not bypass the game's version check.

This is a stationary, offline practice build. Stop on discomfort, double vision or unstable imagery. See [compatibility](COMPATIBILITY.md) and [troubleshooting](TROUBLESHOOTING.md).

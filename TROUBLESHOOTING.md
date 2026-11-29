# Troubleshooting

## The entire view becomes low resolution

The outer render pass covers the scene. The packaged settings application explicitly warns that missed focus frames use the outer image at the selected scale. Its log monitor reports repeated rejected scene frames and recommends a relaunch to measure current geometry.

- Restore the last known working configuration. The developer reported 93% game resolution, 155° target, 60° protected centre and 40% outer scale.
- Close EVO completely. Launch through the settings app and let automatic native calibration finish.
- Change only one setting at a time, using a full relaunch after every change.
- Compare fixed mode and gaze mode; the latter can require larger focus resources.
- Review workspace/bin/logs and workspace/plan-Expanded.txt for the failing condition. Share only sanitised excerpts: remove local paths, usernames and other personal information.

The developer observed fallback after changing game resolution from 93% to 100% and after changing focus/peripheral settings. The exact native-layer cause remains unverified. These symptoms do not prove a hard 20% outer scale limit.

## Launch cancelled or target rejected

The planner rejects unsupported geometry, insufficient focus capacity or invalid parameters. Reduce virtual coverage or protected width, or try fixed mode. Do not bypass checks.

The launcher also verifies the DLL and launcher hashes, source receipt, supported EVO executable, native Pimax runtime and expected layer order. A changed game build or runtime arrangement may prevent launch. Do not disable those checks.

## Comfort or stereo mismatch

Stop immediately. Return to normal VR and do not drive with unstable, distorted or mismatched stereo imagery.

## Reporting an issue

Include headset, GPU, game version, runtime, layer order, target FOV, centre width, outer scale, gaze mode, game resolution, native baseline dimensions (if available) and the relevant sanitised logs. Specify whether the issue occurs in fixed or gaze mode and whether restarting restores operation.

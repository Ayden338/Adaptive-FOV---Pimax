# AdaptiveFOV 1.3 RC3 — package review (30 November 2026)

## Verified package

- Archive: AdaptiveFOV-1.3-RC3-Pimax.zip (15,275,316 bytes; 41 entries).
- SHA-256: cf8a8043a6c6273a9c20d69acd70da2dadb222e83975c21be5e12487f7f615c7
- ZIP CRC checks passed; DLL, launcher and source-receipt hashes match build-result.json.
- DLL: 80c058830c5067ea68ac77a693a221730a85588bd835fc2b24bc27bcdf5e0e05
- Launcher: 6d44cf3616053343b2b740ba44b52bb39553a7a697ab3b3e4cf7c76fdf4bb581 (unchanged)
- Source receipt: 1faa67e18c4a78f9697f00d7b0270c875dd31cce332f443429ef6164e7fc9e23
- Profile calculator: 18f343e11bb5cc0dd3261945520b73ba0dfd3bcc06fc859c95559f6cda8c4aef
- Desktop release 1.3 RC3; underlying receipt still reports 1.2-rc, full-outer-configurable, upstream Sim-QVFR 4aed39bcce6171851a039a7ff29c2e6096a1cde3.
- Receipt reports 83 integrated and 9 portable tests, not independently rerun. Defender unavailable.

## Changes since the supplied 1.2 RC archive

New desktop/trial.py. Changed desktop/profile.py, desktop/settings.py, Run.ps1, Pimax registration.ps1, Read me.txt, layer DLL and both receipts. All other archive entries are byte-identical, including the launcher. The receipt adds range and focus-height patch hashes but not the patches themselves.

- Whole-number domains now 100–179 degrees target, 10–100 degrees centre and 10–100% outer scale; dynamically enumerated feasible choices after calibration. Target must exceed native coverage.
- Cached geometry layout separated from outer-scale validation. Minimum outer scale is max(10, ceil(max(horizontal density, vertical density)/12)); additional packed texture and rounded offered-height checks.
- Fixed mode checks native pixel-grid alignment, including feathering and edge anchors. Gaze mode still requires full internally calibrated vertical field.
- Per-launch native calibration uses a unique capture file, validation before replacing baseline and a workspace launch lock. Trial records capture geometry, runtime and game hashes, layer order, selected settings and unique log.
- Optional GPU replay timestamps, last-good profile confirmation after two successful expanded EndFrame reports within 0.1 degrees and manual stationary visual inspection.
- Startup practice preset 145/60/40, gaze on. The new Load saved reference button sets 155/40/40, gaze off; this differs from the earlier 155/60/40 developer-reported configuration. Neither is a universal validated preset.

## Independent offline checks

Compiled all three Python files successfully without executing Windows launch or registration. Tested synthetic 101-degree stereo geometry (4000 x 4000 per eye, uncanted, asymmetric left/right eye frusta): 155/40/40 fixed gave focus fraction 15%, horizontal density 300%, vertical density 100%; 145/60/40 gaze gave 39%, 255%, 100%. 155/40/10 was rejected with a calculated minimum of 25%. The fixed 155/40/40 allowed centre list had a gap at 79 degrees; this illustrates why enumerating discrete choices is useful. These are synthetic results, not Crystal Super measurements. Tested evidence parser acceptance of two valid reports and reset on out-of-tolerance coverage.

## Outstanding engineering checks

- An accepted EndFrame and coverage value do not prove a fresh focus replay, central sampling fidelity, stereo correctness or sustained stability. The confirmation is manual, not automatic runtime rollback. Expose actual focus success, fallback frames and allocated texture dimensions.
- Verify planner's 12x rule, rounded horizontal and vertical allocation calculations, clamps and pixel alignment against the actual modified native renderer. The current full modified C++/HLSL source is absent.
- Gaze coverage is sampled at 513 positions, not analytically bounded between samples. Internal vertical crop with gaze is still rejected.
- The UI reports estimated dimensions, not actual GPU allocations; VRAM and frame rate are not included in feasibility checks.
- Review cached calibration invalidation and transition between different game/Pimax/crop settings; the launcher does measure again, but a stale UI calibration can restrict selection before launch.
- No measured performance improvement yet. Compare the same stationary offline scene at identical resolution, crop, weather, car and camera. Record native, previous RC and RC3 frame times, VRAM, fallback rates and visual quality; run a separate diagnostic capture using replay_gpu_steps. Leave OFXR unchanged.
- Both INI files retain a local Steam installation path. Clear game_dir_ace in workspace/bin/sim-qvfr.ini and workspace/launch-defaults.ini for a portable distribution after testing discovery. Do not publish private logs/trial receipts.
- No standalone NVIDIA DLL in archive. NGX-related strings include both SDK-unavailable and NGX-started messages; static linkage and redistribution rights remain unverified. Preserve licences and confirm build inputs and artwork rights. No malware scan or Windows/headset execution was performed.

## Publication status

The [V1.3-RC3 release page](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/tag/V1.3-RC3) is now published. The [Windows ZIP](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/download/V1.3-RC3/AdaptiveFOV-1.3-RC3-Pimax.zip) is now attached (15,275,316 bytes); GitHub's reported SHA-256 digest matches the reviewed archive exactly. This confirms asset integrity, not runtime safety or redistribution clearance. The release description is empty and the GitHub pre-release flag is not set. The existing 1.2 release remains separate. Full modified native source and exact patch files are still required for reproducibility.

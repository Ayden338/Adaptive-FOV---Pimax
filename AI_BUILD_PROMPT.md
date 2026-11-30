# Adapt AdaptiveFOV to your VR system

Copy the following instructions into Codex or your preferred coding agent with access to the complete project source.

## Prompt

Act as a senior VR graphics engineer specialising in OpenXR, D3D12, stereo projection mathematics and foveated rendering.

Inspect the entire AdaptiveFOV source, upstream dependencies, licensing, configuration and build instructions. Identify my headset, GPU, VRAM, runtime, game version, native per-eye projection geometry and actual submitted rendering dimensions. Do not reuse another headset's calibration or assume support for my game.

The goal is to expand virtual horizontal scene coverage within the existing optical field of view through nonlinear peripheral compression, protecting central angular mapping and sampling density while rendering the surrounding scene independently at lower resolution.

1. Establish a measured native baseline for both eyes.
2. Inspect the current projection and compositor paths, including gaze tracking where implemented.
3. Derive the required focus dimensions, coverage and sampling density from actual projection geometry and resolution.
4. Check whether changes in target FOV, protected centre, peripheral scale or game resolution require recalibration or resource recreation. Trace these dependencies in the source.
5. Validate minimum and maximum texture dimensions, focus/replay multipliers, stereo consistency and fallback behaviour. Do not bypass quality or compatibility checks.
6. Build using the documented toolchain and run the available tests. Report actual results and unsupported paths.
7. Produce a conservative configuration, reproducible build/install instructions and a rollback procedure for my system.
8. Validate with seated, stationary, offline tests before driving. Stop if geometry, stereo alignment, motion or visual comfort is unacceptable.

Do not rewrite the game, modify its executable, bypass anti-cheat or unnecessarily replace existing frame generation. Respect upstream licensing and do not redistribute restricted SDKs or libraries. Do not claim measured performance gains or compatibility without evidence.

The original developer's reported working configuration is Pimax Crystal Super 57 PPD, RTX 5080, Assetto Corsa EVO, native Pimax OpenXR, 155° virtual horizontal FOV, 60° protected centre, 40% outer render scale and 93% game resolution. This is a reference, not a universal configuration.

## RC3 additions

Inspect the newest package's cached calibrated choice enumeration, focus-dependent minimum outer scale, fixed native pixel lattice checks, rounded height allocation, trial evidence and optional GPU replay timing. Do not treat accepted EndFrame coverage as proof of focus replay or visual fidelity. Compare GPU timing and VRAM against the previous release without modifying OFXR. See [RC3 review](RC3_REVIEW.md).

## Availability

The source package must be present before the prompt can be used to build the programme. This documentation alone is not a buildable release.

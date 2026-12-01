# AdaptiveFOV — Pimax

**More virtual peripheral vision. Protected central detail. Same headset optics.**

Experimental PCVR rendering research for sim racing, developed initially for Assetto Corsa EVO and the Pimax Crystal Super using native OpenXR.

![Conceptual comparison of native and expanded virtual field of view](images/fov-mapping.svg)

## Latest build — 1.3 RC5 (1 December 2026)

RC5 is an experimental Windows x64 practice build for Pimax OpenXR and Assetto Corsa EVO. It adds adjustable protected height and vertical position, horizontal and vertical feather controls, quadratic or cubic peripheral compression, a fixed gaze comparison mode, and recovery suggestions when a configuration is rejected. The protected band is intended to retain native detail; headset clarity and performance at the new settings still require measurement.

## Downloads

**[Download AdaptiveFOV RC5 for Windows (ZIP, 15.30 MB)](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/download/V1.3-RC5/AdaptiveFOV-RC5-Pimax-Windows.zip)** · [Release notes](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/tag/V1.3-RC5) · [RC5 package review](RC5_REVIEW.md)

SHA-256: `28e4f3d6e8a1e132c76de651565473904807117c6bf5ac988d98760ba405133f`

This ZIP is the Windows program. GitHub's automatic source archives are not the Windows build. Extract it into a new writable folder. The release package includes licence notices.

### Earlier builds

[RC3 Windows release](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/tag/V1.3-RC3) · [1.2 FixedCoverage release](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/tag/V1.2-RC)

## What is AdaptiveFOV?

Most headsets have a fixed physical optical field of view. AdaptiveFOV explores a different approach: render a wider virtual scene and progressively compress the additional horizontal scenery towards the edges of the existing viewport, rather than uniformly zooming out.

The objective is to retain central angular geometry and detail while increasing peripheral awareness. Independent focus and outer rendering aim to manage the extra GPU cost. Optional horizontal gaze following moves the protected band and replay focus together.

This does **not** increase physical optical FOV. Peripheral distortion is intentional; central visual equivalence, performance and comfort are not guaranteed.

## Current release status

| Item | Status |
| --- | --- |
| Windows 1.3 RC5 | [Download ZIP](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/download/V1.3-RC5/AdaptiveFOV-RC5-Pimax-Windows.zip); archive integrity and local SHA-256 checked |
| Windows 1.3 RC3 | [Previous release](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/tag/V1.3-RC3) |
| Configuration and setup documentation | [RC5 quick start](QUICK_START.md) |
| Offline profile calculator and warp maths source | [Partial source preview](source-preview/README.md) |
| Complete modified native source | Not published in this repository |

The Windows ZIP includes the compiled launcher and layer DLL, Python settings tools, scripts and licences. RC5 remains a release candidate for stationary, offline practice testing. The complete modified native source is not in the GitHub repository.

## Initial developer testing

| Hardware / setting | Reported configuration |
| --- | --- |
| Headset | Pimax Crystal Super 57 PPD |
| GPU | NVIDIA RTX 5080 |
| Game | Assetto Corsa EVO |
| Runtime | Native Pimax OpenXR |
| Virtual horizontal FOV | 155° |
| Protected centre | 60° |
| Outer render scale | 40% |
| Game resolution | 93% |

This is one developer's reported working configuration, not a benchmark or universal recommendation. For an RC5 first comparison, use 150° target, 40° protected width, 30% outer scale and fixed gaze. Compare 100% protected height with a separate 60% height run and 10% vertical feather. The 155° / 40° / 40% fixed reference is available in the settings panel.

## RC5 controls

| Control | Meaning |
| --- | --- |
| Virtual horizontal FOV | Requested total scene coverage, subject to measured limits |
| Protected width and height | Native detail region; height can be 60–100% |
| Vertical position | Moves a reduced height protected band up or down |
| Outer render scale | Resolution scale of the surrounding image |
| Horizontal and vertical feather | Blend widths at the protected edges |
| Quadratic or cubic curve | Peripheral geometric compression shape |
| Fixed or horizontal gaze | Hold the focus in place or follow eye gaze |

RC5 checks feasible values after native calibration. The settings panel reports predicted pixel counts and an illustrative RGBA8 colour memory estimate; actual GPU memory and frame pacing must be measured from a live session. Close EVO before changing settings and relaunch to recalibrate.

## Getting started

- [Quick start and rollback](QUICK_START.md)
- [How it works: technical architecture](TECHNICAL.md)
- [Troubleshooting and known issues](TROUBLESHOOTING.md)
- [Compatibility](COMPATIBILITY.md)
- [Development history](CHANGELOG.md)
- [RC5 package review](RC5_REVIEW.md)
- [Earlier RC3 package review](RC3_REVIEW.md)
- [Credits and distribution terms](THIRD_PARTY_NOTICES.md)
- [Release audit, verified checksums and publication checklist](RELEASE_AUDIT.md)
- [Recovered source components](source-preview/README.md)

### Build or adapt it for your own headset

Read [AI_BUILD_PROMPT.md](AI_BUILD_PROMPT.md). It contains instructions for Codex or another coding agent to inspect the actual source, measure your headset baseline, calculate a compatible profile and validate a build. Complete modified source is required before a native rebuild; the prompt is not a substitute for the missing source.

## Help test and improve the project

Report reproducible issues via [GitHub Issues](https://github.com/Ayden338/Adaptive-FOV---Pimax/issues). Include headset, GPU, game/runtime version, settings, gaze mode and sanitised diagnostic logs. No other headset or game is currently confirmed supported.

## Credits and safety

Built on [Sim-QVFR by Williem3](https://github.com/Williem3/Sim-QVFR). Required Notice: Copyright (c) 2026 Williem3 (https://github.com/Williem3/Sim-QVFR). Upstream [PolyForm Noncommercial 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0) and separate third-party terms apply.

Experimental software. Begin seated, stationary and offline. Stop on discomfort, double vision, nausea or unstable imagery. Do not bypass game-version or other compatibility checks.

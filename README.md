# AdaptiveFOV — Pimax

**More virtual peripheral vision. Protected central detail. Same headset optics.**

Experimental PCVR rendering research for sim racing, developed initially for Assetto Corsa EVO and the Pimax Crystal Super using native OpenXR.

![Conceptual comparison of native and expanded virtual field of view](images/fov-mapping.svg)

## Download

**[Download the Windows FixedCoverage RC from the release page](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/tag/V1.2-RC)**

The owner has published a ZIP link in the release description. Use that link, not GitHub's automatically generated source-code archives. This is an experimental release candidate; the published archive's contents and checksum have not been independently verified. Read the [quick start](QUICK_START.md) and [release audit](RELEASE_AUDIT.md) first.

## What is AdaptiveFOV?

Most headsets have a fixed physical optical field of view. AdaptiveFOV explores a different approach: render a wider virtual scene and progressively compress the additional horizontal scenery towards the edges of the existing viewport, rather than uniformly zooming out.

The objective is to retain central angular geometry and detail while increasing peripheral awareness. Independent focus and outer rendering aim to manage the extra GPU cost. Optional horizontal gaze following moves the protected band and replay focus together.

This does **not** increase physical optical FOV. Peripheral distortion is intentional; central visual equivalence, performance and comfort are not guaranteed.

## Current release status

| Item | Status |
| --- | --- |
| Windows FixedCoverage RC | [Owner-published ZIP link](https://github.com/Ayden338/Adaptive-FOV---Pimax/releases/tag/V1.2-RC) |
| Configuration and setup documentation | Available |
| AI adaptation prompt | Available |
| Offline profile calculator and warp-maths source | [Available as a partial source preview](source-preview/README.md) |
| Complete modified C++ rendering source / patch | Not yet published |

The supplied package includes a compiled launcher and layer DLL, Python configuration utilities, PowerShell scripts and licence files. It does not contain the complete modified native rendering source. The owner has published a link to the Windows ZIP. The dependency, privacy and redistribution review remains incomplete; the full native source is still pending.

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

This is one developer's reported working configuration, not a benchmark or universal recommendation. The package documentation gives 145° / 60° / 40% as its reference practice preset.

## Controls

| Control | Meaning |
| --- | --- |
| Virtual horizontal FOV (110–179° in UI) | Requested total virtual scene coverage; geometry and texture limits apply |
| Protected centre (40–80°) | Intended angular width of protected central region |
| Outer render scale (10–100%) | Resolution scale of the surrounding render |
| Follow horizontal eye gaze | Optional moving protected band |

The latest packaged launcher captures a fresh native calibration before expanded launch. Settings apply at launch; close EVO before changing them. A missed focus render can cause the entire scene to display at the outer scale. No particular minimum stable outer percentage has been established for 155°.

## Getting started

- [Quick start and rollback](QUICK_START.md)
- [How it works: technical architecture](TECHNICAL.md)
- [Troubleshooting and known issues](TROUBLESHOOTING.md)
- [Compatibility](COMPATIBILITY.md)
- [Development history](CHANGELOG.md)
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

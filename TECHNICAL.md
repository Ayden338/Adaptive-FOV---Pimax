# Rendering architecture

## 1.3 RC3 update

The legacy description below documents 1.2; RC3 changes planner domains to 100–179° / 10–100° / 10–100%. It enumerates feasible whole-number values independently for each control with the other settings fixed. The outer scale floor is max(10, ceil(max(horizontal focus density, vertical density)/12)), with additional packed texture and rounded height checks. Fixed mode tests focus alignment against the native pixel grid. The UI caches layout calculations and reports estimated, not measured, texture dimensions. Gaze still requires full internally calibrated vertical coverage. Trial evidence checks accepted EndFrame coverage, not actual focus success. See [RC3 review](RC3_REVIEW.md) for independent checks and limitations.

This describes the inspected FixedCoverage RC package, not a reconstructed or verified C++ implementation.

## Rendering concept

- Measure native left and right eye projection angles, yaw cant, submitted texture dimensions and runtime recommended dimensions.
- Request wider virtual horizontal scene coverage. Keep the headset's physical optical field unchanged.
- Use nonlinear horizontal mapping to fit the expanded scene into the existing display. The intended protected centre preserves angular geometry; peripheral compression changes apparent shapes, motion and stereo cues.
- The Sim-QVFR replay path renders an outer image covering the scene plus a higher-quality focus region. The compositor combines the two. Missed focus frames use the outer image at the selected scale.
- Optional horizontal gaze warp moves the protected band and its replay focus together; the supplied readme describes fixed total coverage, preservation of the straight-ahead mapping at fixation, local relaxation of compression, and smoothing through brief gaze tracking gaps.

## Profile mathematics

The packaged `desktop/profile.py` uses native per-eye angular bounds and cant to derive head-relative coverage and expanded per-eye tangent spans. It requires the requested FOV to exceed native coverage, be no greater than twice native coverage, and stay within per-eye and head-relative ±89.5° limits.

For fixed mode it computes focus width from the protected region plus feathering and uses a conservative density based on the source/native tangent-span ratio, baseline width and runtime recommended width, with a 5% allowance. The horizontal focus density is rounded upward in increments of 5 percentage points. Focus width and density are checked against packed texture capacity.

Gaze mode additionally requires the full calibrated vertical field; it estimates worst-case focus coverage and sampling requirements across gaze positions, using a 3% allowance for its density calculation. Requests beyond capacity are rejected.

| Constraint | Packaged planner |
| --- | --- |
| UI virtual FOV | 110–179° (not guaranteed achievable) |
| Protected centre | 40–80° total |
| Outer render scale | 10–100% |
| Maximum calculated focus density | 400% |
| Maximum per-eye focus width | 8,192 px |
| Maximum focus height | 16,384 px |

The planner passes outer scale into both periphery_scale and eye_scale. It does not derive a minimum peripheral percentage unique to 155° / 40°. A valid profile does not prove the replay or compositor can operate stably with it.

## Launch-time dependency

The `Run.ps1` expanded path for revision full-outer-configurable captures a new baseline, waits for an AFOV_RUNTIME record, closes the native session, generates a profile from the measurement and launches the expanded session. The controls apply at launch, not as a promise of safe live texture reallocation.

The current package pins upstream Sim-QVFR commit `4aed39bcce6171851a039a7ff29c2e6096a1cde3`. Its receipt lists the upstream and patch hashes, but not the full modified C++ implementation. Consequently the precise native-layer fallback and live resource lifecycle cannot be independently audited from the supplied ZIP.

See [Troubleshooting](TROUBLESHOOTING.md).

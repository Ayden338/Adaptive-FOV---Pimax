# AdaptiveFOV — Pimax

Experimental PCVR field-of-view expansion for sim racing using progressive horizontal peripheral compression and independent focus/peripheral rendering.

## Status

Documentation preview; latest source package pending upload and licence review.

Initial developer testing: Pimax Crystal Super 57 PPD, RTX 5080, Assetto Corsa EVO, native Pimax OpenXR. Reported working configuration: 155° virtual FOV, 60° protected centre, 40% outer scale, 93% game resolution.

Changing baseline resolution or focus/peripheral settings has triggered low-resolution fallback. Other headsets and games are untested. Physical optical FOV is unchanged; peripheral geometry and motion cues are distorted. No performance or compatibility guarantee.

## Credits

Built upon [Sim-QVFR](https://github.com/Williem3/Sim-QVFR) by Williem3. Upstream and third-party licence terms apply; verify before redistribution.

Start with stationary, seated, offline testing. Stop on discomfort, double vision or unstable imagery.

# FixedCoverage RC release audit

**Latest package:** see [1.3 RC3 review](RC3_REVIEW.md) for the new ZIP hash, verification results, source limitations and remaining redistribution checks. The historical audit below applies to 1.2.

## Archive inspected

- User-supplied package: AdaptiveFOV-Pimax-FixedCoverage-RC - fantastic.zip
- SHA-256: c6c8f77d0f30d7f5309ce0f03a98e6b830303d9ac88875436381d7c230d77ea4
- Version: 1.2-rc; revision: full-outer-configurable
- Pinned Sim-QVFR commit: 4aed39bcce6171851a039a7ff29c2e6096a1cde3

The archive contains the compiled launcher and layer, Python profile/settings code, PowerShell launch/registration scripts, configuration, artwork, translations, notices and build receipts. It does not contain the modified C++/HLSL source or the exact gaze-warp patch.

## Integrity checks

The SHA-256 hashes of the layer DLL, launcher EXE and source receipt match the values in workspace/build-result.json. This establishes internal consistency only, not safety, authorship or independently reproduced compilation. The build receipt reports 83 integrated and 9 portable tests; these have not been rerun during this audit.

| Component | SHA-256 |
| --- | --- |
| sim-qvfr.dll | 9D6485D036A1EE06AF217D660AF0432A902EBA3DD0C7D71882E5EC47720FB71C |
| sim-qvfr-launcher.exe | 6D44CF3616053343B2B740BA44B52BB39553A7A697AB3B3E4CF7C76FDF4BB581 |
| source-receipt.json | F8F819CA9D89F282AFABA0DD4557229738C56A8AE56C35B46ED1AB5ECD241C9E |

## Privacy

Two INI files contain a local Steam game installation path. Clear game_dir_ace in workspace/bin/sim-qvfr.ini and workspace/launch-defaults.ini before public distribution. Do not include private calibration logs or saved machine-specific settings. An initial text scan found no obvious credential patterns; this is not a comprehensive secret or malware scan.

## Redistribution

The included PolyForm Noncommercial 1.0.0 licence explicitly permits noncommercial distribution and permitted changes subject to its notice and other terms. The separate notices prohibit redistributing covered NVIDIA components. No standalone NVIDIA runtime DLL is present. The compiled layer contains NGX-related strings, including a message indicating a build without the NGX SDK; strings alone cannot prove whether a restricted statically linked SDK component is present.

Before releasing binaries, confirm the original build's SDK configuration and link inputs, preserve the complete original licence bundle, and verify the rights to bundled artwork and other dependencies. Do not assume the upstream licence covers every component.

## Release checklist

- [x] Public project documentation.
- [x] Initial archive integrity check.
- [x] Identify machine-specific paths.
- [ ] Recover the exact modified native source and patches from the local Codex workspace.
- [ ] Verify SDK/link inputs and redistribution rights.
- [ ] Reproduce the build from pinned sources.
- [ ] Test the clean release on a fresh configuration; document recovery.
- [ ] Publish source and, when authorised, the matching Windows package and checksum.

The current documentation is not an installable release.

## Follow-up source recovery and SDK verification

The pinned upstream [CMake configuration](https://github.com/Williem3/Sim-QVFR/blob/4aed39bcce6171851a039a7ff29c2e6096a1cde3/CMakeLists.txt#L82-L99) only enables the optional NGX SDK when the SDK header is present and [links its static library conditionally](https://github.com/Williem3/Sim-QVFR/blob/4aed39bcce6171851a039a7ff29c2e6096a1cde3/CMakeLists.txt#L145-L148). The supplied DLL's normal import table lists Windows and DirectX libraries, not an NVIDIA DLL. The message "this build has no NGX SDK (CMake: NGX_SDK_DIR)" is additional evidence consistent with an SDK-free build, but string and import scans do not rule out statically linked code. No binary release is authorised by these checks alone.

The original RC source archive was compared with the current source receipt. The warp header matches exactly. The bridge header, QVFR math header and integration patch hashes differ. The latest gaze headers and gaze patch are not in the old archive. The receipt is a hash inventory, not recoverable source code.

The exact available profile calculator and matching warp header have now been published in [source-preview](source-preview/README.md), and their Git blob hashes were verified against the extracted originals.

To complete the release, obtain the actual modified source tree or exact patches from the developer's Windows workspace, plus the CMake cache, compile definitions and linker inputs (confirm NGX_SDK_DIR is empty and no nvsdk_ngx_s library is linked). Rebuild from that source without the optional restricted SDK, preserve notices, and validate the resulting package. A new binary build must have its own updated receipt and hashes.

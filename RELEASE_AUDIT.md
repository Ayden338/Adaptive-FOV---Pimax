# FixedCoverage RC release audit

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

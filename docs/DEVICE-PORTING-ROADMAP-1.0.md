# NOVA OS — Device Porting Roadmap 1.0

This roadmap is ordered by dependency. Do not skip a gate to reach a build faster.

## Gate 0 — Repository integrity (current)
- [x] Record target model and installed firmware observations.
- [x] Add a read-only candidate-kernel inventory.
- [x] Add CI checks for the device profile and repository safety.
- [ ] Review the complete source tree and licensing.
- [ ] Record the exact device variant and CSC from the phone.

Exit: profile and evidence are internally consistent.

## Gate 1 — Firmware evidence (next)
Collect, without modifying the phone:
- exact model, CSC, AP/PDA, CP and CSC identifiers from Settings or Download Mode;
- the matching official stock firmware package and its published checksum;
- extracted metadata for boot, recovery, dtbo, vbmeta, vendor, odm and super images where present;
- partition sizes, boot image header version, ramdisk format and AVB/dm-verity metadata;
- kernel config, module list, device-tree/DTBO identity and build fingerprint.

Do not upload copyrighted firmware archives or proprietary binaries into this repository. Store only metadata and hashes unless redistribution rights are clear.

Exit: a reviewed firmware-evidence report is complete and every unknown is listed.

## Gate 2 — Kernel source compatibility
- Pin the candidate source to an immutable commit.
- Compare Samsung source release/changelist with the exact firmware build.
- Compare the candidate defconfig with the stock kernel configuration.
- Verify device-tree sources, overlays, modules and symbol/version expectations.
- Resolve the Clang/GCC toolchain discrepancy with actual version output.
- Review all submodules and licenses.

Exit: a maintainer can reproduce the candidate source/toolchain and explain why it matches the target firmware. Matching only the string 4.19.198 is not sufficient.

## Gate 3 — Android platform and vendor integration
- Establish whether a maintained device tree/product configuration exists.
- Identify required vendor blobs and their redistribution restrictions.
- Verify Android platform branch, vendor interface level and VINTF compatibility.
- Define init, fstab, SELinux and permissions changes with reviewable diffs.
- Keep SELinux enforcing; do not disable security controls to hide integration errors.

Exit: build inputs are complete, licensed and target-compatible.

## Gate 4 — Reproducible build
- Use a maintained 64-bit Linux runner or remote build host.
- Pin toolchains, dependencies, source commits and build container/image digests.
- Build first in CI without connected-device flashing.
- Publish logs, manifests, checksums and SBOM/license inventory.
- Sign release artifacts only after the build and review gates pass.

Exit: clean, repeatable build from pinned inputs.

## Gate 5 — Validation and release
- Run static checks and platform test suites.
- Validate image metadata and partition-size limits.
- Test boot only on a dedicated, recoverable test device with a verified stock restore route.
- Document known issues, data-loss risks and recovery steps.
- Publish a release only after human review of test evidence.

## Current blockers
The candidate kernel repository is archived and its checked-in build metadata targets Android 12, while the target device profile records Android 14. A Clang revision mismatch is documented. Exact source/changelist, stock config, device tree, vendor interfaces, boot image metadata, AVB state and a verified recovery route remain unproven.

**Current decision: research and read-only validation only. No kernel build or flashable package is authorized by the current evidence.**

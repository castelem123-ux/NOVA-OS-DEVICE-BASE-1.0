# NOVA OS — Kernel compatibility audit 1.0

Audit date: 2026-12-07
Target device: Samsung Galaxy A04s, SM-A047F/DSN (codename a04s)
Target firmware reported by the phone: Android 14, build UP1A.231005.007.A047FXXSGEZH2
Reported kernel: 4.19.198-28701120-abA047FXXSGEZH2

## Candidate source inspected

Repository: https://github.com/ravindu644/android_kernel_a047f_eur
Default branch: `sus`
Inspected branch commit: `45ba5ede76bb5ba920445e410ba62344b1e9d878`
Repository status: archived (read-only)
Description: Kernel Source for SM-A047F (Galaxy A04s)

## Findings supported by repository files

1. The source Makefile declares Linux kernel version 4.19.198. This matches the numeric upstream version in the phone's reported kernel string, but does not prove that the source is the exact Samsung build.
2. `arch/arm64/configs/exynos850-a04sxx_defconfig` exists. Its header identifies Linux/arm64 4.19.198 and records Clang 11.0.1 based on Android LLVM revision r383902.
3. `README_Kernel.txt` describes the build environment as Android 12 (`PLATFORM_VERSION=12`, `ANDROID_MAJOR_VERSION=s`) and requests `make exynos850-a04sxx_defconfig`.
4. The inspected branch's `build.sh` also exports Android 12 build variables. It selects a bundled Clang wrapper under `clang-r353983c`, while the defconfig header records r383902. This is a toolchain metadata discrepancy that must be resolved before a reproducible build.
5. The source Makefile pins a bundled AArch64 Android GCC 4.9 wrapper. The repository includes a KernelSU-Next submodule. Neither fact establishes compatibility with the installed stock firmware.
6. The repository's build workflow accepts a release tag and invokes its own build script, which can create a boot image and an Odin tar. NOVA OS CI must not invoke that workflow or publish its outputs.

## Compatibility decision

**NOT VERIFIED — DO NOT BUILD A FLASHABLE IMAGE OR FLASH THIS SOURCE.**

The source is a plausible A04s kernel candidate: device-specific defconfig exists and the 4.19.198 base version matches. However, the target phone reports Android 14 and a Samsung-specific build suffix, while the candidate's checked-in build instructions target Android 12. The exact Samsung source changelist, exact defconfig used for A047FXXSGEZH2, device-tree match, toolchain identity, vendor/module ABI, boot image header and ramdisk, partition layout, AVB/rollback requirements, and stock recovery route have not been established.

A kernel version match alone is insufficient. Do not unlock the bootloader, root, wipe, or flash during this audit.

## Required evidence before a real build

- Obtain the exact stock firmware package for build A047FXXSGEZH2 and verify its authenticity/integrity.
- Extract metadata from the stock boot/vendor_boot (if present), dtb/dtbo, vendor, modules and vbmeta images without writing to the phone.
- Compare the stock kernel configuration (`/proc/config.gz` if available or extracted config) against the candidate defconfig.
- Match Samsung source release/changelist and source commit to the exact firmware build.
- Resolve the Clang r353983c versus r383902 discrepancy using actual compiler binaries/version output.
- Verify all device-tree sources and overlays used for the target variant.
- Document boot image header/version, ramdisk format, partition sizes/layout, AVB and rollback behavior.
- Define a tested, device-specific stock restoration path before any boot-chain modification.

## Safe next action

Run the automated source inventory workflow in this repository. It is a read-only source audit and must not compile, package, sign, release, or flash anything.

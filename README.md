# NOVA OS — DEVICE BASE 1.0
Target: Samsung Galaxy A04s (SM-A047F/DSN), codename `a04s`

This package is a **device research/configuration starter kit**. It is NOT a bootable OS,
kernel image, recovery image, Odin package, or flashable ZIP. Nothing here changes the phone.

## Confirmed from the user's Software information screen
- Android: 14
- Build: `UP1A.231005.007.A047FXXSGEZH2`
- Baseband: `A047FXXSGEZH1`
- Kernel: `4.19.198-28701120-abA047FXXSGEZH2`
- Device family: SM-A047F
- SE for Android: Enforcing
- Knox: 3.10
- RAM reported by user: 3 GB

## Current technical decision
Start by researching a compatible Android-based userspace and preserve the vendor/kernel
interfaces. Do not attempt a generic AOSP flash or replace the kernel until the exact
device tree, defconfig, vendor blobs, partition layout, boot image format, AVB/verity
and bootloader constraints have been established.

The public kernel repository below is a candidate source, not yet proven to match the
exact installed firmware revision:
https://github.com/ravindu644/android_kernel_a047f_eur
It is archived (read-only). Its existence does not establish that it builds or boots
against `A047FXXSGEZH2`.

## Build host
The user's Windows 7 32-bit PC is not a suitable native Android kernel/AOSP build host.
Use a maintained 64-bit Linux environment or a remote Linux CI runner. This kit does
not attempt a build because the matching defconfig and complete device-specific source
set have not yet been verified.

## Safe next milestone
Collect source metadata and compare:
1. repository branches/tags and commit history;
2. available `a04s` defconfig files;
3. kernel version and toolchain expectations;
4. device tree and vendor dependencies;
5. firmware partition/boot image metadata for the exact build.

Only after this audit should a reproducible kernel build be attempted. Test first in a
recoverable development workflow; do not flash unverified images.

## Firmware evidence workflow

The exact stock firmware package for the installed build is required before kernel/device compatibility can be assessed. Keep the archive and extracted proprietary images outside this repository. On a trusted computer, extract a local copy and run the read-only inventory tool:

```sh
python3 device/firmware_inspect.py /path/to/extracted-firmware --output /path/outside/extracted-firmware/nova-firmware-inventory.json
```

Review the generated JSON alongside [the firmware evidence template](docs/FIRMWARE-EVIDENCE-TEMPLATE.md). The inventory is preliminary evidence only; it does not authenticate Samsung packages or establish boot, vendor, AVB, or kernel compatibility. Current status remains **NOT VERIFIED** until the exact package and required interfaces are independently checked.

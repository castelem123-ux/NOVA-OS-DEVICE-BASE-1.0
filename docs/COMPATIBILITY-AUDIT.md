# Compatibility audit — SM-A047F / A047FXXSGEZH2

## Known from device screenshot
The phone reports Android 14, baseband `A047FXXSGEZH1`, and kernel
`4.19.198-28701120-abA047FXXSGEZH2`. SELinux is Enforcing and Knox is 3.10.

## External research notes
- A public repository titled “Kernel Source for SM-A047F (Galaxy A04s)” exists:
  https://github.com/ravindu644/android_kernel_a047f_eur
- GitHub marks that repository archived on 2025-12-31. Treat it as read-only.
- Public firmware listings associate `A047FXXSGEZH2` with Android 14 and Exynos 850.
- Public device specification records identify the A04s as ARM64 / Exynos 850.
These sources are useful leads, not proof that the archived kernel tree is an exact
match for the installed firmware.

## Blocking checks (not yet completed)
- [ ] Identify the exact defconfig used by the installed firmware.
- [ ] Verify kernel source commit against Samsung changelist/build metadata.
- [ ] Verify compiler version and build flags.
- [ ] Identify device tree source and overlays.
- [ ] Inventory proprietary vendor components and firmware.
- [ ] Determine boot image header/version, ramdisk format and partition layout.
- [ ] Understand AVB, dm-verity, rollback protection and bootloader state.
- [ ] Establish a verified stock-firmware recovery path.

## Decision
No kernel or boot image should be generated or flashed until the blocking checks are
resolved. A matching kernel version string alone is insufficient.

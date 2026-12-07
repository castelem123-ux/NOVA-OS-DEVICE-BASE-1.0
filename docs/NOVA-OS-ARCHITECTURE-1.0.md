# NOVA OS 1.0 GENESIS — Architecture

## Project identity
NOVA OS is a device-specific Android-based operating-system project targeting the Samsung Galaxy A04s (SM-A047F/DSN, codename `a04s`). This repository is currently a research and device-porting foundation, not a distributable operating system.

## Target baseline
- SoC: Samsung Exynos 850
- CPU architecture: ARM64
- Display: 720 × 1600
- User-reported memory: 3 GB
- Installed firmware recorded for this project: Android 14, build `UP1A.231005.007.A047FXXSGEZH2`
- Reported kernel: `4.19.198-28701120-abA047FXXSGEZH2`
- SELinux: Enforcing

Treat values copied from the device profile as observations, not as proof of source compatibility.

## Intended layers
1. **Boot and hardware enablement** — boot chain, kernel, device tree, modules, firmware interfaces and verified recovery path.
2. **Android platform** — framework, system services, init configuration, product/board configuration and SELinux policy.
3. **Vendor integration** — proprietary vendor components and HAL compatibility, subject to their licenses.
4. **NOVA experience** — launcher, setup flow, wallpapers, settings customizations and NOVA-branded applications.
5. **Release engineering** — reproducible builds, artifact provenance, checksums, test reports and documented installation/recovery instructions.

## Current state
Only the device profile, source-candidate research, compatibility notes and CI checks exist at this stage. There is no NOVA kernel, Android product tree, vendor image, recovery image, OTA package or flashable release.

## Non-goals for this milestone
- No generic desktop Linux ISO for this phone.
- No claims of Android 15 support.
- No bootloader unlocking, rooting, wiping, flashing or modification of a connected phone.
- No redistribution of Samsung firmware or proprietary blobs without confirming permission.

## Architecture acceptance criteria
A component is not marked ready until its source, license, target firmware compatibility, build inputs and test evidence are documented. A successful CI run validates repository checks only; it does not prove that an image boots on hardware.

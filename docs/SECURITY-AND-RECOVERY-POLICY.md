# NOVA OS — Security and Recovery Policy

## Safety baseline
The target phone is a personal device. Repository automation must never issue commands that unlock the bootloader, root, wipe, format, repartition, flash, sideload or otherwise write to a connected device.

## Required safeguards before any hardware test
1. Confirm the exact model is SM-A047F and not a related model such as SM-A047M.
2. Record the current CSC, full firmware build, bootloader binary revision and device state.
3. Obtain the exact stock firmware for the same model and compatible bootloader revision.
4. Verify the download using a trusted published checksum and retain an offline copy.
5. Confirm that stock restoration is possible with the available computer, drivers and cable.
6. Back up user data and verify the backup can be read.
7. Use a dedicated test device whenever possible; do not use a primary phone for first boot tests.
8. Require explicit human approval for any future destructive operation.

## Android security requirements
- Keep SELinux enforcing.
- Do not disable AVB, dm-verity or rollback protection as a shortcut.
- Do not embed private signing keys, tokens, passwords or firmware credentials in Git.
- Keep proprietary firmware and vendor blobs outside public repositories unless redistribution rights are established.
- Pin third-party actions and source dependencies to reviewed immutable versions/commits for release workflows.
- Generate checksums and provenance for every release artifact.

## CI policy
CI is limited to source inspection, metadata validation, static checks and non-flashing build preparation. It must not access USB devices or invoke Odin, Heimdall, fastboot flashing, ADB sideload, recovery installation or partition-writing tools.

## Incident response
If a test device fails to boot, stop further experiments. Preserve logs and device state, then follow the pre-verified stock recovery procedure for that exact model and bootloader revision. Never improvise partition images or downgrade firmware across a bootloader anti-rollback boundary.

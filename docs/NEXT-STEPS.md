# Next steps

1. Obtain and inspect the candidate kernel repository without modifying the phone.
2. Locate the `a04s` defconfig and device-tree files.
3. Compare source metadata with the installed build and firmware package.
4. Set up a 64-bit Linux build runner (remote CI is appropriate for this project).
5. Produce a reproducible test build only after the audit passes.
6. Keep the original Samsung firmware and recovery route available.

## Important
Do not unlock the bootloader, root, wipe, or flash as part of this preparation stage.
Those steps can erase data, trip Knox, or make the phone unbootable.

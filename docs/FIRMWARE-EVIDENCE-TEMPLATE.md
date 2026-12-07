# NOVA OS — Stock Firmware Evidence Record

Copy this file to a private working record and fill it using the exact SM-A047F handset and matching stock package. Do not commit copyrighted firmware archives, proprietary binaries, personal data, serial numbers or account identifiers.

## Device identity
- Model shown in Settings:
- Model shown in Download Mode:
- CSC / sales code:
- AP / PDA:
- CP:
- CSC package:
- Bootloader binary revision:
- Android version:
- Build fingerprint:
- Security patch level:

## Firmware package integrity
- Official source / provider:
- Download date:
- Published checksum algorithm and value:
- Locally calculated checksum:
- Match: yes / no
- Archive filename and byte size:

## Extracted image inventory
Run the read-only tool against a directory of files already extracted on a trusted computer:

```sh
python3 device/firmware_inspect.py /path/to/extracted-firmware --output /path/outside/extracted-firmware/nova-firmware-inventory.json
```

Attach or paste the generated JSON report for review. The tool only inventories files, calculates SHA-256 hashes and identifies basic signatures. It does not validate Samsung firmware authenticity, fully parse boot images, extract partitions or prove compatibility.

## Required image metadata
Record, where present:
- boot.img: header version, page size, kernel/ramdisk sizes, cmdline, OS version/patch level
- vendor_boot.img: header version, ramdisk fragments and vendor ramdisk table
- dtbo.img / DTB: board IDs, revisions and overlay mapping
- vbmeta.img: AVB descriptors, rollback index/location, chained vbmeta references
- super.img: logical partition metadata and group sizes
- vendor / odm: VINTF manifest, HAL versions, vendor security patch level
- kernel modules: filenames, vermagic, dependencies and symbol requirements

Use format-aware Android tooling for deeper parsing. Keep the original files unchanged and work on copies.

## Compatibility conclusions
- Exact model and variant confirmed:
- Firmware package checksum verified:
- Kernel source changelist matched:
- Defconfig compared:
- Device tree / DTBO matched:
- Vendor and module ABI reviewed:
- Boot image layout validated:
- AVB / rollback constraints understood:
- Verified stock restore route:
- Reviewer and date:

Until every relevant item is evidenced, status remains **NOT VERIFIED**. Do not unlock, root, wipe or flash the handset as part of evidence collection.

#!/usr/bin/env python3
"""Read-only inventory of extracted Android firmware files.

This tool never writes to the input directory or communicates with a device.
It hashes files and identifies a few well-known Android image signatures.
It is an inventory aid, not a complete image parser or compatibility verifier.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import struct
from pathlib import Path

MAGIC = {
    b"ANDROID!": "android-boot-image",
    b"AVB0": "android-verified-boot-vbmeta",
    b"\x3a\xff\x26\xed": "android-sparse-image",
    b"VNDRBOOT": "android-vendor-boot-image",
    b"\xd7\xb7\xab\x1e": "ext4-filesystem",
}


def identify(path: Path) -> dict:
    digest = hashlib.sha256()
    size = 0
    head = b""
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            if len(head) < 4096:
                head += chunk[: 4096 - len(head)]
            digest.update(chunk)
            size += len(chunk)

    kinds = [label for magic, label in MAGIC.items() if head.startswith(magic)]
    result = {
        "path": path.as_posix(),
        "size_bytes": size,
        "sha256": digest.hexdigest(),
        "signatures": kinds,
    }

    # Android boot image header v0-v4 begins with ANDROID! and has a
    # little-endian header_version at offset 40. Report only the field;
    # do not infer full header validity from this one value.
    if head.startswith(b"ANDROID!") and len(head) >= 44:
        version = struct.unpack_from("<I", head, 40)[0]
        result["boot_header_version_field"] = version
        result["boot_header_note"] = "candidate field only; validate with a format-aware parser"
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("firmware_dir", type=Path, help="directory containing already-extracted firmware files")
    parser.add_argument("--output", type=Path, help="write JSON report to this separate path (default: stdout)")
    args = parser.parse_args()

    root = args.firmware_dir.resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    entries = []
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        entries.append(identify(path))

    report = {
        "tool": "NOVA OS read-only firmware inspector",
        "input_directory": str(root),
        "file_count": len(entries),
        "files": entries,
        "limitations": [
            "Inventory and SHA-256 only; no image extraction or modification.",
            "Signatures are hints and do not establish image authenticity or compatibility.",
            "Boot header field is not a complete boot image validation.",
            "No firmware is uploaded, installed, flashed, or sent to a device.",
        ],
    }
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        output = args.output.resolve()
        if output == root or root in output.parents:
            parser.error("--output must be outside the firmware input directory")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

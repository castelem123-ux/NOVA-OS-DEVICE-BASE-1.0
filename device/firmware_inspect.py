#!/usr/bin/env python3
"""Read-only inventory of extracted Android firmware files."""
from __future__ import annotations
import argparse, hashlib, json, struct
from pathlib import Path

MAGIC = {
    b"ANDROID!": "android-boot-image",
    b"AVB0": "android-verified-boot-vbmeta",
    b"\x3a\xff\x26\xed": "android-sparse-image",
    b"VNDRBOOT": "android-vendor-boot-image",
    b"\xd7\xb7\xab\x1e": "ext4-filesystem",
}

def identify(path: Path) -> dict:
    digest, size, head = hashlib.sha256(), 0, b""
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            if len(head) < 4096:
                head += chunk[:4096-len(head)]
            digest.update(chunk); size += len(chunk)
    result = {"path": path.as_posix(), "size_bytes": size,
              "sha256": digest.hexdigest(),
              "signatures": [label for magic, label in MAGIC.items() if head.startswith(magic)]}
    if head.startswith(b"ANDROID!") and len(head) >= 44:
        result["boot_header_version_field"] = struct.unpack_from("<I", head, 40)[0]
        result["boot_header_note"] = "candidate field only; validate with a format-aware parser"
    return result

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("firmware_dir", type=Path, help="directory of already-extracted firmware files")
    parser.add_argument("--output", type=Path, help="write JSON report outside the input directory")
    args = parser.parse_args()
    root = args.firmware_dir.resolve()
    if not root.is_dir(): parser.error(f"not a directory: {root}")
    entries = [identify(p) for p in sorted(root.rglob("*")) if p.is_file()]
    report = {"tool":"NOVA OS read-only firmware inspector", "input_directory":str(root),
      "file_count":len(entries), "files":entries,
      "limitations":["Inventory and SHA-256 only; no image extraction or modification.",
        "Signatures are hints and do not establish authenticity or compatibility.",
        "Boot header field is not a complete boot image validation.",
        "No firmware is uploaded, installed, flashed, or sent to a device."]}
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        output=args.output.resolve()
        if output == root or root in output.parents: parser.error("--output must be outside input directory")
        output.parent.mkdir(parents=True, exist_ok=True); output.write_text(rendered, encoding="utf-8")
    else: print(rendered, end="")
    return 0

if __name__ == "__main__": raise SystemExit(main())

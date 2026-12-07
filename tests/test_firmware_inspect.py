import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / "tools" / "firmware_inspect.py"
SPEC = importlib.util.spec_from_file_location("firmware_inspect", MODULE)
firmware_inspect = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(firmware_inspect)


class FirmwareInspectorTests(unittest.TestCase):
    def test_identifies_android_boot_magic_and_header_field(self):
        with tempfile.TemporaryDirectory() as tmp:
            image = Path(tmp) / "boot.img"
            data = bytearray(128)
            data[:8] = b"ANDROID!"
            data[40:44] = (3).to_bytes(4, "little")
            image.write_bytes(data)
            result = firmware_inspect.identify(image)
            self.assertIn("android-boot-image", result["signatures"])
            self.assertEqual(result["boot_header_version_field"], 3)
            self.assertEqual(result["size_bytes"], 128)
            self.assertEqual(len(result["sha256"]), 64)

    def test_identifies_vbmeta_and_sparse_signatures(self):
        with tempfile.TemporaryDirectory() as tmp:
            vbmeta = Path(tmp) / "vbmeta.img"
            sparse = Path(tmp) / "system.sparse"
            vbmeta.write_bytes(b"AVB0" + bytes(32))
            sparse.write_bytes(b"\x3a\xff\x26\xed" + bytes(32))
            self.assertIn("android-verified-boot-vbmeta", firmware_inspect.identify(vbmeta)["signatures"])
            self.assertIn("android-sparse-image", firmware_inspect.identify(sparse)["signatures"])

    def test_empty_file_is_inventoried(self):
        with tempfile.TemporaryDirectory() as tmp:
            empty = Path(tmp) / "empty.bin"
            empty.write_bytes(b"")
            result = firmware_inspect.identify(empty)
            self.assertEqual(result["size_bytes"], 0)
            self.assertEqual(result["signatures"], [])


if __name__ == "__main__":
    unittest.main()

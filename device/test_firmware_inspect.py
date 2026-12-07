import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE = Path(__file__).with_name("firmware_inspect.py")
SPEC = importlib.util.spec_from_file_location("firmware_inspect", MODULE)
firmware_inspect = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(firmware_inspect)

class FirmwareInspectorTests(unittest.TestCase):
    def test_boot_image_signature_and_header_field(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"boot.img"; data=bytearray(128)
            data[:8]=b"ANDROID!"; data[40:44]=(3).to_bytes(4,"little"); p.write_bytes(data)
            result=firmware_inspect.identify(p)
            self.assertIn("android-boot-image", result["signatures"])
            self.assertEqual(result["boot_header_version_field"],3)
            self.assertEqual(len(result["sha256"]),64)
    def test_vbmeta_and_sparse_signatures(self):
        with tempfile.TemporaryDirectory() as tmp:
            a=Path(tmp)/"vbmeta.img"; b=Path(tmp)/"system.sparse"
            a.write_bytes(b"AVB0"+bytes(32)); b.write_bytes(b"\x3a\xff\x26\xed"+bytes(32))
            self.assertIn("android-verified-boot-vbmeta",firmware_inspect.identify(a)["signatures"])
            self.assertIn("android-sparse-image",firmware_inspect.identify(b)["signatures"])
    def test_empty_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"empty"; p.write_bytes(b"")
            result=firmware_inspect.identify(p)
            self.assertEqual(result["size_bytes"],0); self.assertEqual(result["signatures"],[])

if __name__ == "__main__": unittest.main()

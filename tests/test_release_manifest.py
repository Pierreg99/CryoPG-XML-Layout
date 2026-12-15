import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("release_manifest", Path(__file__).resolve().parents[1]/"scripts/release_manifest.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class ReleaseManifestTests(unittest.TestCase):
    def test_artifacts_and_mutation(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            (directory/"test.whl").write_bytes(b"wheel")
            with self.assertRaises(ValueError):
                module.manifest(directory, "a"*40)
            (directory/"test.tar.gz").write_bytes(b"source")
            before = module.manifest(directory, "a"*40)
            self.assertEqual(len(before["artifacts"]),2)
            (directory/"test.whl").write_bytes(b"changed")
            self.assertNotEqual(before,module.manifest(directory,"a"*40))
            with self.assertRaises(ValueError):
                module.manifest(directory,"main")

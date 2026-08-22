from __future__ import annotations

import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


REPO = Path(__file__).resolve().parents[1]
MODULE_PATH = REPO / "code" / "verify_manifest.py"
SPEC = importlib.util.spec_from_file_location("verify_manifest", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("could not load public manifest verifier")
verify_manifest = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(verify_manifest)


class ManifestVerifierTests(unittest.TestCase):
    def test_accepts_complete_manifest_and_rejects_tampering(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            payload = b"exact\n"
            (root / "data.txt").write_bytes(payload)
            manifest = {
                "file_count": 1,
                "total_bytes": len(payload),
                "manifest_self_exclusion": True,
                "sidecar_path": "provenance/MANIFEST.sha256",
                "ephemeral_exclusions": [".DS_Store", "._*", "__pycache__/"],
                "files": [{
                    "relative_path": "data.txt",
                    "size_bytes": len(payload),
                    "sha256": hashlib.sha256(payload).hexdigest(),
                    "classification": "PUBLIC_RESEARCH_ARTIFACT",
                    "source_relation": "test fixture",
                }],
            }
            (root / "provenance").mkdir()
            manifest_path = root / "provenance" / "MANIFEST.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            manifest_digest = hashlib.sha256(manifest_path.read_bytes()).hexdigest()
            (root / "provenance" / "MANIFEST.sha256").write_text(
                f"{manifest_digest}  provenance/MANIFEST.json\n", encoding="utf-8"
            )
            self.assertEqual(verify_manifest.verify(root, manifest_path)["file_count"], 1)
            (root / "data.txt").write_text("tampered\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                verify_manifest.verify(root, manifest_path)

    def test_rejects_unsafe_sidecar_and_symlink(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            payload = b"exact\n"
            outside = root.parent / "outside-manifest-fixture.txt"
            outside.write_bytes(payload)
            try:
                (root / "data.txt").symlink_to(outside)
                manifest = {
                    "file_count": 1,
                    "total_bytes": len(payload),
                    "manifest_self_exclusion": True,
                    "sidecar_path": "../MANIFEST.sha256",
                    "ephemeral_exclusions": [".DS_Store", "._*", "__pycache__/"],
                    "files": [{
                        "relative_path": "data.txt",
                        "size_bytes": len(payload),
                        "sha256": hashlib.sha256(payload).hexdigest(),
                        "classification": "PUBLIC_RESEARCH_ARTIFACT",
                        "source_relation": "negative fixture",
                    }],
                }
                manifest_path = root / "MANIFEST.json"
                manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
                with self.assertRaises(ValueError):
                    verify_manifest.verify(root, manifest_path)

                manifest["sidecar_path"] = "MANIFEST.sha256"
                manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
                digest = hashlib.sha256(manifest_path.read_bytes()).hexdigest()
                (root / "MANIFEST.sha256").write_text(
                    f"{digest}  MANIFEST.json\n", encoding="utf-8"
                )
                with self.assertRaises(ValueError):
                    verify_manifest.verify(root, manifest_path)
            finally:
                outside.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()

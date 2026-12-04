import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCAFFOLD = Path(__file__).resolve().parents[1] / "assets" / "site-profile"


class SiteBuildTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(prefix="site-profile-test-")
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        shutil.copy(SCAFFOLD / "build-site.py", self.root)
        self.source = self.root / "site"
        self.source.mkdir()
        self.template = '<title>{{site:identity.name}}</title><a href="{{site:url:contact.phoneUrl}}">{{site:identity.name}}</a><p>{{site:extensions.offerings.0.name}}</p>'
        (self.source / "index.html").write_text(self.template, encoding="utf-8")
        self.profile = {"schemaVersion": 1, "status": "draft", "identity": {"name": "Coffee & Co"},
                        "contact": {"phoneUrl": "tel:+256700000000"},
                        "extensions": {"offerings": [{"name": "Breakfast"}]},
                        "unused": "UNPUBLISHED-TEST-VALUE"}

    def run_build(self, *args, success=True):
        (self.root / "site-profile.json").write_text(json.dumps(self.profile), encoding="utf-8")
        result = subprocess.run([sys.executable, str(self.root / "build-site.py"), *args],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0 if success else 1, result.stderr)
        return result

    def test_gate_reuse_and_preview_isolation(self):
        self.run_build(success=False)
        self.run_build("--preview")
        self.assertFalse((self.root / "dist").exists())
        self.profile["status"] = "ready"
        self.run_build()
        dist = self.root / "dist"
        previous = (dist / "index.html").read_text()
        self.assertEqual(previous.count("Coffee &amp; Co"), 2)
        self.assertIn("Breakfast", previous)
        self.assertNotIn("UNPUBLISHED-TEST-VALUE", previous)
        self.assertFalse((dist / "site-profile.json").exists())
        self.profile["identity"]["name"] = "The New Café"
        self.profile["status"] = "draft"
        self.run_build("--preview")
        self.assertEqual((dist / "index.html").read_text(), previous)
        self.profile["status"] = "ready"
        self.run_build()
        self.assertEqual((dist / "index.html").read_text(encoding="utf-8").count("The New Café"), 2)

    def test_failed_release_preserves_previous_output(self):
        self.profile["status"] = "ready"
        self.run_build()
        dist = self.root / "dist" / "index.html"
        previous = dist.read_bytes()
        self.profile["contact"]["phoneUrl"] = "javascript:alert(1)"
        self.assertIn("Use a relative URL", self.run_build(success=False).stderr)
        self.assertEqual(dist.read_bytes(), previous)
        self.profile["contact"] = {}
        self.assertIn("Profile field is missing", self.run_build(success=False).stderr)
        self.assertEqual(dist.read_bytes(), previous)

    def test_recover_interrupted_swap_and_reject_git_checkout(self):
        self.profile["status"] = "ready"
        self.run_build()
        dist = self.root / "dist"
        dist.rename(self.root / "dist.previous")
        self.run_build()
        self.assertTrue((dist / "index.html").is_file())
        (dist / ".git").mkdir()
        self.assertIn("Git checkout", self.run_build(success=False).stderr)
        self.assertTrue((dist / ".git").is_dir())

    def test_excludes_private_files_and_rejects_parallel_build(self):
        self.profile["status"] = "ready"
        (self.source / ".env").write_text("PRIVATE=1", encoding="utf-8")
        self.assertIn("hidden or linked entries", self.run_build(success=False).stderr)
        self.assertFalse((self.root / "dist").exists())
        (self.source / ".env").unlink()
        (self.root / ".dist.build-lock").mkdir()
        self.run_build(success=False)
        self.assertTrue((self.root / ".dist.build-lock").is_dir())


if __name__ == "__main__":
    unittest.main()

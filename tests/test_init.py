import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CLI = Path(__file__).resolve().parents[1] / "init.py"
CORE = ["AGENTS.md", "style-guide.md", "REVIEW.md", "feature-map.MD", "docs/agent-workflow.md"]

class BootstrapTests(unittest.TestCase):
    def run_cli(self, path, *args, code=0):
        p = subprocess.run([sys.executable, str(CLI), str(path), *args], text=True, capture_output=True)
        self.assertEqual(p.returncode, code, p.stdout + p.stderr)
        return p.stdout

    def config(self, path):
        return json.loads((path / ".alpaca/config.json").read_text())

    def test_detection_and_cli(self):
        cases = [
            ("web", {"package.json": '{"dependencies":{"react":"19"}}'}),
            ("pwa", {"manifest.webmanifest": "{}"}),
            ("game", {"package.json": '{"dependencies":{"three":"1"}}'}),
            ("typescript", {"tsconfig.json": "{}"}),
            ("python", {"pyproject.toml": "[project]"}),
            ("monorepo", {"pnpm-workspace.yaml": "packages: []"}),
            ("general", {}),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for profile, seed in cases:
                root = Path(tmp) / profile
                root.mkdir()
                for f, v in seed.items():
                    (root / f).write_text(v)
                self.run_cli(root)
                self.assertEqual(self.config(root)["profile"], profile)
                for f in CORE:
                    self.assertTrue((root / f).is_file(), f)
                self.assertTrue((root / ".agents/skills/alpaca-review/SKILL.md").is_file())
                self.assertFalse((root / ".github/workflows/alpaca-docs.yml").exists())
                self.assertEqual(self.run_cli(root, "--check").count("CREATE"), 0)
                for f, v in seed.items():
                    self.assertEqual((root / f).read_text(), v)

    def test_dry_run_and_check_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "missing"
            out = self.run_cli(root, "--profile", "pwa", "--dry-run")
            self.assertIn("CREATE", out)
            self.assertFalse(root.exists())
            self.run_cli(root, "--check", code=1)
            self.assertFalse(root.exists())

    def test_repeat_and_preserve(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            old = b"owner instructions\r\n"
            (root / "AGENTS.md").write_bytes(old)
            (root / "feature-map.md").write_text("existing lower-case map")
            (root / "package.json").write_text('{"dependencies":{"react":"19"}}')
            out = self.run_cli(root)
            self.assertIn("PRESERVE", out)
            self.assertEqual((root / "AGENTS.md").read_bytes(), old)
            self.assertFalse((root / "feature-map.MD").exists())
            before = {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}
            out = self.run_cli(root)
            self.assertIn("Created 0 file(s)", out)
            after = {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}
            self.assertEqual(before, after)
            self.assertEqual((root / "feature-map.md").read_text(), "existing lower-case map")

    def test_explicit_profile_optional_workflow_and_no_skills(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "project"
            self.run_cli(root, "--profile", "game", "--no-skills", "--github-workflow")
            self.assertEqual(self.config(root)["profile"], "game")
            self.assertFalse((root / ".agents").exists())
            self.assertTrue((root / ".github/workflows/alpaca-docs.yml").is_file())
            self.run_cli(root)
            self.assertFalse((root / ".agents").exists())

    def test_never_follow_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, outside = Path(tmp) / "root", Path(tmp) / "outside"
            root.mkdir(); outside.mkdir()
            try:
                (root / "docs").symlink_to(outside, target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("Symlink creation unavailable")
            out = self.run_cli(root)
            self.assertIn("symlink component", out)
            self.assertFalse((outside / "agent-workflow.md").exists())

if __name__ == "__main__":
    unittest.main()

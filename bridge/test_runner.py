"""Focused unit tests for the RustChunk Codespaces bridge runner."""
import tempfile
import unittest
from pathlib import Path

import runner


class SafeWorkspaceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name).resolve()

    def tearDown(self):
        self.temp.cleanup()

    def test_rejects_parent_traversal(self):
        with self.assertRaises(runner.BridgeError):
            runner.safe_path(self.root, "../outside.txt")

    def test_rejects_absolute_path(self):
        with self.assertRaises(runner.BridgeError):
            runner.safe_path(self.root, str(self.root / "file.txt"))

    def test_rejects_credentials_and_git_internals(self):
        for name in (".env", ".env.production", ".git/config", ".ssh/id_ed25519",
                     ".local/token", "signing.pem", "release.jks"):
            with self.subTest(name=name):
                with self.assertRaises(runner.BridgeError):
                    runner.safe_path(self.root, name)

    def test_create_read_write_delete_round_trip(self):
        created = runner.write_file(
            self.root, {"path": "docs/sample.txt", "content": "first"},
            create_only=True,
        )
        self.assertTrue(created["created"])
        self.assertEqual(
            runner.read_file(self.root, {"path": "docs/sample.txt"})["content"],
            "first",
        )

        updated = runner.write_file(
            self.root, {"path": "docs/sample.txt", "content": "second"},
            create_only=False,
        )
        self.assertFalse(updated["created"])
        self.assertEqual(
            runner.read_file(self.root, {"path": "docs/sample.txt"})["content"],
            "second",
        )

        deleted = runner.delete_file(self.root, {"path": "docs/sample.txt"})
        self.assertEqual(deleted["path"], "docs/sample.txt")
        self.assertFalse((self.root / "docs/sample.txt").exists())

    def test_list_skips_hidden_credentials(self):
        (self.root / "visible.txt").write_text("ok", encoding="utf-8")
        (self.root / ".env").write_text("not for bridge", encoding="utf-8")
        hidden = self.root / ".local"
        hidden.mkdir()
        (hidden / "token").write_text("not for bridge", encoding="utf-8")

        result = runner.list_files(self.root, {"path": "."})
        listed = {item["path"] for item in result["items"]}
        self.assertIn("visible.txt", listed)
        self.assertNotIn(".env", listed)
        self.assertFalse(any(path.startswith(".local/") for path in listed))


if __name__ == "__main__":
    unittest.main()

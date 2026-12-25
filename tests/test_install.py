import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from install import install


class InstallTest(unittest.TestCase):
    def test_codex(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = install("codex", pathlib.Path(tmp))
            self.assertTrue((path / "SKILL.md").is_file())

    def test_claude_copies_agents(self):
        with tempfile.TemporaryDirectory() as tmp:
            install("claude", pathlib.Path(tmp))
            self.assertEqual(len(list((pathlib.Path(tmp) / ".claude/agents").glob("*.md"))), 15)


if __name__ == "__main__":
    unittest.main()

"""CLI-independent checks for the shared agent entry points."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from scripts.check_agents import ALIAS, ROOT, SKILL, check_files


class AgentEntryTest(TestCase):
    def test_checkout(self):
        if (ROOT / ALIAS).is_file() and not (ROOT / ALIAS).is_symlink():
            self.skipTest("Symlinks disabled in checkout. See docs/agents.md")
        check_files(ROOT)

    def test_bad_links_and_stale_copy(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / SKILL).mkdir(parents=True)
            (root / ALIAS).mkdir(parents=True)
            for file in (SKILL/'SKILL.md', Path('AGENTS.md'), Path('CLAUDE.md')):
                (root / file).write_bytes((ROOT / file).read_bytes())
            with self.assertRaisesRegex(ValueError, 'symlink'):
                check_files(root)
            (root / ALIAS).rmdir()
            try:
                (root / ALIAS).symlink_to('../../.agents/skills/missing', target_is_directory=True)
            except OSError:
                self.skipTest('OS does not allow symlinks')
            with self.assertRaisesRegex(ValueError, 'symlink'):
                check_files(root)

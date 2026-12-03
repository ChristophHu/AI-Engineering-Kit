import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.kit = self.base / 'kit'
        self.target = self.base / 'project'
        self.kit.mkdir()
        for name in ('install.sh', 'kit_installer.py'):
            shutil.copy(ROOT / name, self.kit / name)
        for path in ('.codex/agents/a', '.codex/rules/r', '.codex/skills/demo/SKILL.md',
                     '.codex/ai-engineering/references/ref'):
            dest = self.kit / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text('original')

    def run_install(self, ok=True):
        result = subprocess.run(['bash', str(self.kit / 'install.sh'), str(self.target)],
                                text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result

    def bump(self, value='1.0.1'):
        script = self.kit / 'install.sh'
        script.write_text(script.read_text().replace('KIT_VERSION="1.0.0"', f'KIT_VERSION="{value}"'))

    def test_install_update_and_preservation(self):
        self.target.mkdir()
        (self.target / 'AGENTS.md').write_text('Eigene Regeln\n')
        self.run_install()
        manifest = self.target / '.codex/ai-engineering/install-manifest.json'
        self.assertEqual(json.loads(manifest.read_text())['version'], '1.0.0')
        idea = self.target / '.codex/IDEA.md'
        idea.write_text('Meine Idee')
        (self.target / '.codex/skills/eigener').mkdir()
        (self.target / '.codex/skills/eigener/SKILL.md').write_text('eigen')
        (self.kit / '.codex/rules/r').write_text('aktualisiert')
        (self.kit / '.codex/skills/demo/SKILL.md').unlink()
        self.bump('1.10.0')
        self.run_install()
        self.assertEqual((self.target / '.codex/rules/r').read_text(), 'aktualisiert')
        self.assertFalse((self.target / '.agents/skills/demo/SKILL.md').exists())
        self.assertEqual(idea.read_text(), 'Meine Idee')
        self.assertTrue((self.target / '.codex/skills/eigener/SKILL.md').exists())
        self.assertTrue((self.target / 'AGENTS.md').read_text().startswith('Eigene Regeln\n'))
        self.assertEqual(json.loads(manifest.read_text())['version'], '1.10.0')
        script = self.kit / 'install.sh'
        script.write_text(script.read_text().replace('1.10.0', '1.9.0'))
        self.run_install(ok=False)

    def test_same_version_and_modified_file_block_update(self):
        self.run_install()
        self.run_install(ok=False)
        self.bump()
        local = self.target / '.codex/rules/r'
        local.write_text('lokal geändert')
        result = self.run_install(ok=False)
        self.assertIn('.codex/rules/r', result.stderr)
        self.assertEqual(local.read_text(), 'lokal geändert')
        self.assertEqual(json.loads((self.target / '.codex/ai-engineering/install-manifest.json').read_text())['version'], '1.0.0')

    def test_legacy_overwrite_and_agents_preservation(self):
        path = self.target / '.codex/rules/r'
        path.parent.mkdir(parents=True)
        path.write_text('alte Version')
        (self.target / '.codex/IDEA.md').write_text('Meine Idee')
        (self.target / 'AGENTS.md').write_text('vorher\n<!-- AI-ENGINEERING-KIT:START -->alt<!-- AI-ENGINEERING-KIT:END -->\nnachher\n')
        self.run_install()
        self.assertEqual(path.read_text(), 'original')
        self.assertEqual((self.target / '.codex/IDEA.md').read_text(), 'Meine Idee')
        agents = (self.target / 'AGENTS.md').read_text()
        self.assertTrue(agents.startswith('vorher\n'))
        self.assertTrue(agents.endswith('\nnachher\n'))

    def test_modified_agents_block(self):
        self.run_install()
        self.bump()
        agents = self.target / 'AGENTS.md'
        agents.write_text(agents.read_text().replace('## AI Engineering Kit', '## Lokal geändert'))
        self.run_install(ok=False)
        self.assertIn('Lokal geändert', agents.read_text())

    def test_new_file_collision_is_not_overwritten(self):
        self.run_install()
        self.bump()
        new = self.kit / '.codex/rules/new'
        new.write_text('Kit')
        local = self.target / '.codex/rules/new'
        local.write_text('Projekt')
        self.run_install(ok=False)
        self.assertEqual(local.read_text(), 'Projekt')

    def test_symlink_is_rejected(self):
        self.target.mkdir()
        (self.target / '.codex').symlink_to(self.base, target_is_directory=True)
        self.run_install(ok=False)


if __name__ == '__main__':
    unittest.main()

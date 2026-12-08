import json
import re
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
        shutil.copy(ROOT / 'install.py', self.kit / 'install.py')
        for path in ('.codex/agents/a', '.codex/rules/r', '.codex/skills/demo/SKILL.md',
                     '.codex/ai-engineering/references/ref'):
            dest = self.kit / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text('original')

    def run_install(self, ok=True):
        result = subprocess.run(['python3', str(self.kit / 'install.py'), str(self.target)],
                                text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result

    def bump(self, value='1.0.6'):
        script = self.kit / 'install.py'
        script.write_text(re.sub(r"KIT_VERSION = '[^']+'", f"KIT_VERSION = '{value}'", script.read_text()))

    def test_install_update_and_preservation(self):
        self.target.mkdir()
        (self.target / 'AGENTS.md').write_text('Eigene Regeln\n')
        self.run_install()
        manifest = self.target / '.codex/ai-engineering/install-manifest.json'
        self.assertEqual(json.loads(manifest.read_text())['version'], '1.0.5')
        idea = self.target / '.codex/idea/idea.md'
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
        script = self.kit / 'install.py'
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
        self.assertEqual(json.loads((self.target / '.codex/ai-engineering/install-manifest.json').read_text())['version'], '1.0.5')

    def test_legacy_overwrite_and_agents_preservation(self):
        path = self.target / '.codex/rules/r'
        path.parent.mkdir(parents=True)
        path.write_text('alte Version')
        (self.target / '.codex/IDEA.md').write_text('Meine Idee')
        (self.target / 'AGENTS.md').write_text('vorher\n<!-- AI-ENGINEERING-KIT:START -->alt<!-- AI-ENGINEERING-KIT:END -->\nnachher\n')
        self.run_install()
        self.assertEqual(path.read_text(), 'original')
        self.assertEqual((self.target / '.codex/idea/idea.md').read_text(), 'Meine Idee')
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

    def test_new_install_creates_idea_in_folder_and_prints_guidance(self):
        result = self.run_install()
        self.assertIn('Projektbeschreibung', (self.target / '.codex/idea/idea.md').read_text())
        self.assertIn('.codex/idea/', result.stdout)
        self.assertIn('$project-init', result.stdout)

    def test_interactive_description_can_reference_future_image(self):
        code = 'import sys, runpy; sys.stdin.isatty = lambda: True; sys.argv = sys.argv[1:]; runpy.run_path(sys.argv[0], run_name="__main__")'
        result = subprocess.run(['python3', '-c', code, str(self.kit / 'install.py'), str(self.target)],
                                input='Meine App\nWie auf ![Skizze](skizze.png)\n\n', text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        idea = (self.target / '.codex/idea/idea.md').read_text()
        self.assertIn('Meine App', idea)
        self.assertIn('![Skizze](skizze.png)', idea)
        self.assertLess(result.stdout.index('Projektname'), result.stdout.index('Beschreibe das Projekt'))

    def test_interactive_empty_name_preserves_description(self):
        code = 'import sys, runpy; sys.stdin.isatty = lambda: True; sys.argv = sys.argv[1:]; runpy.run_path(sys.argv[0], run_name="__main__")'
        result = subprocess.run(['python3', '-c', code, str(self.kit / 'install.py'), str(self.target)],
                                input='\nMeine Beschreibung\n\n', text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Meine Beschreibung', (self.target / '.codex/idea/idea.md').read_text())

    def test_interactive_existing_idea_is_not_prompted_or_changed(self):
        idea = self.target / '.codex/idea/idea.md'
        idea.parent.mkdir(parents=True)
        idea.write_text('Bestehende Idee')
        code = 'import sys, runpy; sys.stdin.isatty = lambda: True; sys.argv = sys.argv[1:]; runpy.run_path(sys.argv[0], run_name="__main__")'
        result = subprocess.run(['python3', '-c', code, str(self.kit / 'install.py'), str(self.target)],
                                input='', text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(idea.read_text(), 'Bestehende Idee')
        self.assertNotIn('Wie lautet der Projektname', result.stdout)

    def test_legacy_idea_is_copied_without_removing_original(self):
        legacy = self.target / '.codex/IDEA.md'
        legacy.parent.mkdir(parents=True)
        legacy.write_text('Meine alte Idee')
        self.run_install()
        self.assertEqual(legacy.read_text(), 'Meine alte Idee')
        self.assertEqual((self.target / '.codex/idea/idea.md').read_text(), 'Meine alte Idee')
        new = self.target / '.codex/idea/idea.md'
        new.write_text('Ergänzte Idee')
        image = new.parent / 'skizze.png'
        image.write_bytes(b'bild')
        self.bump()
        self.run_install()
        self.assertEqual(new.read_text(), 'Ergänzte Idee')
        self.assertEqual(image.read_bytes(), b'bild')
        self.bump('1.0.6')
        legacy.write_text('Alte Idee verändert')
        self.run_install(ok=False)
        self.assertEqual(new.read_text(), 'Ergänzte Idee')

    def test_two_ideas_cause_conflict_without_changes(self):
        legacy = self.target / '.codex/IDEA.md'
        new = self.target / '.codex/idea/idea.md'
        new.parent.mkdir(parents=True)
        legacy.write_text('alt')
        new.write_text('neu')
        result = self.run_install(ok=False)
        self.assertIn('Konflikt', result.stderr)
        self.assertEqual(legacy.read_text(), 'alt')
        self.assertEqual(new.read_text(), 'neu')
        self.assertFalse((self.target / 'AGENTS.md').exists())

    def test_idea_directory_symlink_is_rejected(self):
        (self.target / '.codex').mkdir(parents=True)
        (self.target / '.codex/idea').symlink_to(self.base, target_is_directory=True)
        self.run_install(ok=False)

    def test_versioned_update_migrates_existing_idea(self):
        self.bump('1.0.3')
        self.run_install()
        new = self.target / '.codex/idea/idea.md'
        legacy = self.target / '.codex/IDEA.md'
        new.rename(legacy)
        legacy.write_text('Idee aus Version 1')
        self.bump('1.0.4')
        self.run_install()
        self.assertEqual(new.read_text(), 'Idee aus Version 1')
        self.assertEqual(legacy.read_text(), 'Idee aus Version 1')
        self.assertEqual(json.loads((self.target / '.codex/ai-engineering/install-manifest.json').read_text())['version'], '1.0.4')


if __name__ == '__main__':
    unittest.main()

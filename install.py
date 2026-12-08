#!/usr/bin/env python3
"""Install and update only files owned by the AI Engineering Kit."""

import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import sys
import tempfile

# Bei jeder veröffentlichten Änderung am installierten Kit erhöhen (MAJOR.MINOR.PATCH).
KIT_VERSION = '1.0.5'
START = '<!-- AI-ENGINEERING-KIT:START -->'
END = '<!-- AI-ENGINEERING-KIT:END -->'
MANIFEST = '.codex/ai-engineering/install-manifest.json'
BLOCK = '''<!-- AI-ENGINEERING-KIT:START -->
## AI Engineering Kit

Für Entwicklungsaufgaben beachte `.codex/rules/RULES.md` und den passenden Ablauf in `.codex/rules/WORKFLOW.md`. Spec-Driven Development ist der Standard für mehrteilige oder unklare Anforderungen; halte einfache Änderungen leichtgewichtig. Skills liegen unter `.codex/skills/` und `.agents/skills/`.

Beim ersten Arbeitsauftrag nach dieser Installation prüfe zuerst den Repository-Status und folge `.codex/skills/git-workflow-and-versioning/SKILL.md`: Nutze ein vorhandenes Repository ohne verschachteltes `.git`; initialisiere mit `git init` nur dann am Projektstamm, wenn noch kein Repository zuständig ist. Erstelle bei einem frischen Repository nach Prüfung der Dateien direkt den ersten Commit.

Beginne die Arbeit an einer neuen oder noch unklaren Projektidee mit `$project-init` und lies dazu `.codex/idea/idea.md` sowie `.codex/skills/project-init/SKILL.md`. Berücksichtige vorhandene Projektunterlagen und bereits bestätigte Entscheidungen. Starte keine erneute Projektinitialisierung für eine konkrete neue Funktion in einem etablierten Projekt; nutze dafür `$project-add-feature`.
<!-- AI-ENGINEERING-KIT:END -->'''
IDEA = '''# Projektbeschreibung

Beschreibe die für dieses Projekt relevanten Punkte, zum Beispiel:

- Projekt- oder App-Name
- Ziel des Projekts
- Plattform (native Apple-App, Web-App oder beides)
- Frontend-Technologie (z. B. Next.js oder Angular)
- Anwendungsstruktur, Systemdesign und weitere Technologien
- Referenzprodukt und Nutzer
- Monetarisierung und Integrationen
- Datenbankstrukturen
'''


def fail(message):
    raise ValueError(message)


def version(value):
    if not isinstance(value, str) or not re.fullmatch(r'(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)', value):
        fail(f'Ungültige Version {value!r}; erwartet wird MAJOR.MINOR.PATCH.')
    return tuple(map(int, value.split('.')))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def safe_path(root, relative):
    p = PurePosixPath(relative)
    if p.is_absolute() or not p.parts or any(x in ('.', '..') for x in p.parts):
        fail(f'Ungültiger Manifestpfad: {relative}')
    if not (relative.startswith('.codex/agents/') or relative.startswith('.codex/rules/') or
            relative.startswith('.codex/skills/') or relative.startswith('.codex/ai-engineering/references/') or
            relative.startswith('.agents/skills/')):
        fail(f'Nicht erlaubter Manifestpfad: {relative}')
    path = root
    for part in p.parts:
        path = path / part
        if path.is_symlink():
            fail(f'Symbolischer Link im Zielpfad: {path}')
    return path


def section(data):
    text = data.decode('utf-8')
    if text.count(START) != text.count(END) or text.count(START) > 1:
        fail('AGENTS.md enthält unvollständige oder mehrfache Kit-Markierungen.')
    if START not in text:
        return text, None
    a, b = text.index(START), text.index(END)
    if b < a:
        fail('AGENTS.md enthält Markierungen in falscher Reihenfolge.')
    return text, text[a:b + len(END)]


def main():
    if len(sys.argv) != 2:
        fail(f'Verwendung: python3 {sys.argv[0]} /pfad/zum/projekt')
    kit_version = KIT_VERSION
    target_name = sys.argv[1]
    current_version = version(kit_version)
    source = Path(__file__).resolve().parent
    target = Path(target_name).resolve()
    if target == source:
        fail('Das Kit kann nicht in seinen eigenen Paketordner installiert werden.')
    if target.exists() and not target.is_dir():
        fail(f'Der Zielpfad ist kein Ordner: {target}')
    if not (source / '.codex/ai-engineering/references').is_dir():
        fail('Kit-Dateien oder gemeinsame Referenzen fehlen.')

    files = {}
    for category in ('agents', 'rules', 'skills', 'ai-engineering/references'):
        base = source / '.codex' / category
        if not base.is_dir():
            fail(f'Kit-Verzeichnis fehlt: {base}')
        for item in sorted(base.rglob('*')):
            if item.is_symlink():
                fail(f'Symbolischer Link im Kit wird nicht unterstützt: {item}')
            if item.is_file() and item.name != '.DS_Store':
                rel = item.relative_to(source).as_posix()
                files[rel] = (item.read_bytes(), stat.S_IMODE(item.stat().st_mode))
                if category == 'skills':
                    files['.agents/skills/' + item.relative_to(base).as_posix()] = files[rel]

    manifest_path = target / MANIFEST
    # Metadata and its parents must not redirect writes outside the project.
    for part in (target / '.codex', target / '.codex/ai-engineering', manifest_path, target / 'AGENTS.md', target / '.codex/IDEA.md', target / '.codex/idea', target / '.codex/idea/idea.md'):
        if part.is_symlink():
            fail(f'Symbolischer Link im Zielpfad: {part}')
    old = None
    if manifest_path.exists():
        try:
            old = json.loads(manifest_path.read_text(encoding='utf-8'))
            if not isinstance(old, dict) or old.get('format') != 1 or not isinstance(old.get('files'), dict):
                fail('Installationsmanifest ist ungültig.')
            if current_version <= version(old.get('version')):
                fail(f'Update nicht möglich: Kit-Version {kit_version} ist nicht größer als installierte Version {old["version"]}.')
            if not re.fullmatch(r'[0-9a-f]{64}', old.get('agents_block_sha256', '')):
                fail('Prüfsumme des AGENTS.md-Abschnitts ist ungültig.')
            for name, sha in old['files'].items():
                if not isinstance(name, str) or not isinstance(sha, str) or not re.fullmatch(r'[0-9a-f]{64}', sha):
                    fail('Ungültiger Eintrag im Installationsmanifest.')
                safe_path(target, name)
        except (OSError, json.JSONDecodeError, TypeError) as exc:
            fail(f'Installationsmanifest kann nicht gelesen werden: {exc}')

    agents_path = target / 'AGENTS.md'
    agents_data = agents_path.read_bytes() if agents_path.exists() else b''
    agents_text, existing_block = section(agents_data)
    if old and (existing_block is None or digest(existing_block.encode()) != old['agents_block_sha256']):
        fail('Konflikt: Der Kit-Abschnitt in AGENTS.md wurde geändert oder fehlt.')
    if existing_block is not None:
        agents_text = agents_text.replace(existing_block, BLOCK, 1)
    else:
        agents_text += ('\n\n' if agents_text else '') + BLOCK + '\n'

    conflicts = []
    for name in sorted(set(files) | (set(old['files']) if old else set())):
        path = safe_path(target, name)
        if path.exists() and not path.is_file():
            conflicts.append(name)
        elif old and name in old['files']:
            if not path.is_file() or digest(path.read_bytes()) != old['files'][name]:
                conflicts.append(name)
        elif old and path.exists():
            conflicts.append(name)
    if conflicts:
        fail('Konflikte in Kit-Dateien; keine Änderungen vorgenommen:\n' + '\n'.join(conflicts))

    idea_path = target / '.codex/idea/idea.md'
    legacy_idea_path = target / '.codex/IDEA.md'
    idea_data = None
    legacy_hash = None
    if legacy_idea_path.exists():
        legacy_data = legacy_idea_path.read_bytes()
        legacy_hash = digest(legacy_data)
        if idea_path.exists() and (not old or old.get('legacy_idea_sha256') != legacy_hash):
            fail('Konflikt: Alte und neue Projektidee sind vorhanden. Bitte gleiche .codex/IDEA.md und .codex/idea/idea.md ab.')
        if not idea_path.exists():
            idea_data = legacy_data
    if not idea_path.exists() and idea_data is None:
        if sys.stdin.isatty():
            print('Wie lautet der Projektname oder Name der zukünftigen Anwendung? (optional)')
            project_name = sys.stdin.readline().strip()
            print('Beschreibe das Projekt. Beende die Eingabe mit einer leeren Zeile:')
            lines = []
            for line in sys.stdin:
                if not line.strip():
                    break
                lines.append(line.rstrip('\n'))
            idea_data = ('# Projektbeschreibung\n\n' + '\n'.join(lines) + '\n') if lines else IDEA
            if project_name:
                idea_data = f'# Projektname\n\n{project_name}\n\n' + idea_data
        else:
            idea_data = IDEA

    new_manifest = {'format': 1, 'version': kit_version,
                    'agents_block_sha256': digest(BLOCK.encode()),
                    'files': {name: digest(data) for name, (data, _) in sorted(files.items())}}
    if legacy_hash is not None:
        new_manifest['legacy_idea_sha256'] = legacy_hash
    writes = {target / name: value for name, value in files.items()}
    writes[agents_path] = (agents_text.encode(), 0o644)
    if idea_data is not None:
        writes[idea_path] = (idea_data if isinstance(idea_data, bytes) else idea_data.encode(), 0o644)
    writes[manifest_path] = ((json.dumps(new_manifest, indent=2, ensure_ascii=False) + '\n').encode(), 0o644)
    deletes = [safe_path(target, name) for name in (old['files'] if old else {}) if name not in files]

    # Back up before the first change. Writes use same-directory atomic replace;
    # on an ordinary exception restore every file already touched.
    target.mkdir(parents=True, exist_ok=True)
    touched = []
    with tempfile.TemporaryDirectory(prefix='.kit-update-', dir=target) as temp:
        backup = Path(temp)
        def replace(path, data, mode):
            path.parent.mkdir(parents=True, exist_ok=True)
            fd, name = tempfile.mkstemp(prefix='.kit-', dir=path.parent)
            try:
                with os.fdopen(fd, 'wb') as stream:
                    stream.write(data)
                os.chmod(name, mode)
                os.replace(name, path)
            finally:
                if os.path.exists(name):
                    os.unlink(name)

        try:
            for index, path in enumerate([p for p in writes if p != manifest_path] + deletes + [manifest_path]):
                existed = path.exists()
                saved = backup / str(index)
                mode = stat.S_IMODE(path.stat().st_mode) if existed else None
                if existed:
                    shutil.copyfile(path, saved)
                touched.append((path, existed, saved, mode))
                if path in writes:
                    data, desired_mode = writes[path]
                    replace(path, data, mode if existed and path in (agents_path, idea_path) else desired_mode)
                else:
                    path.unlink()
        except Exception:
            for path, existed, saved, mode in reversed(touched):
                if existed:
                    replace(path, saved.read_bytes(), mode)
                elif path.exists():
                    path.unlink()
            raise
    print(f'AI Engineering Kit {kit_version} in {target} installiert bzw. aktualisiert.')
    if idea_data == IDEA:
        print(f'Ergänze die Projektbeschreibung in {idea_path}.')
    print('Vor $project-init kannst du .codex/idea/idea.md bearbeiten und Bilder in .codex/idea/ ablegen; Verlinkungen sind optional.')
    if old is None and existing_block is not None:
        print('Bisherige Installation ohne Versionsdatei übernommen; bestehende Kit-Dateien wurden überschrieben.')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, UnicodeError) as error:
        print(f'Fehler: {error}', file=sys.stderr)
        sys.exit(1)

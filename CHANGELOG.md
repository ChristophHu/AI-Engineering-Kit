# Changelog

Wichtige Änderungen am AI Engineering Kit werden hier dokumentiert.

## 1.0.5

### Geändert

- Bei einer neuen interaktiven Installation wird der Projekt- oder App-Name vor der Beschreibung abgefragt.
- `$project-init` berücksichtigt alle Bilder im Ideenordner einschließlich Unterordnern, auch ohne Verweis in der Projektidee.

## 1.0.4

### Hinzugefügt

- Referenzbilder können im Ideenordner abgelegt und in der Projektbeschreibung verlinkt werden. `$project-init` berücksichtigt sie bei der Produkterkundung.

### Geändert

- Die Projektidee liegt unter `.codex/idea/idea.md`. Bei Updates wird die bisherige `.codex/IDEA.md` kopiert und erhalten; bei unabhängigen alten und neuen Dateien wird ein Konflikt gemeldet. Vorhandene Verweise auf den alten Pfad müssen angepasst werden.

## Noch nicht veröffentlicht

### Hinzugefügt

- Das Kit steht unter der MIT-Lizenz.
- Dieses Changelog dokumentiert Änderungen ab Version 1.0.1.

### Geändert

- Der Installer wird direkt mit `python3 install.py` gestartet. Er ersetzt `install.sh` und `kit_installer.py`.
- Jede neue Feature-Idee, einschließlich Erweiterungen, erhält eine eigene Spec. Umgesetzte Features behalten Status und Abschlusszeitpunkt.
- Implementierungspläne für Feature-Specs werden bei einem gesonderten Planungsauftrag in derselben Feature-Datei festgehalten.

## 1.0.0

### Hinzugefügt

- Versionierte Installation und Aktualisierung mit Prüfsummen und Konflikterkennung.
- `$project-add-feature` zur Aufnahme und Spezifikation neuer Features.
- Vorgaben für die Struktur neuer SwiftUI-Projekte.

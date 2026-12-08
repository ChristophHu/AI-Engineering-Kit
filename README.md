# AI Engineering Kit für Codex

Ein projektübergreifend wiederverwendbares Spec-Driven-Development-Kit. Die Paketdateien liegen im Verzeichnis `.codex`; nach der Installation enthält das Zielprojekt dort die Unterordner `agents`, `rules` und `skills`. Das Installationsskript kopiert die Skills zusätzlich an Codex' projektweiten Skill-Erkennungspfad `.agents/skills` und ergänzt `AGENTS.md` um einen kurzen Verweis auf die Kit-Regeln.

## Installation in einem Codex-Projekt

Führe das Installationsskript aus dem Kit-Ordner aus und gib den gewünschten Ziel-Projektordner als Argument an. Der Ordner wird angelegt, falls er noch nicht existiert:

```sh
python3 install.py /pfad/zum/projekt
```

Beispiel:

```sh
python3 install.py "$HOME/Projects/mein-projekt"
```

Ohne genau einen Zielpfad bricht das Skript mit einer Verwendungshilfe ab. Das Kit wird nicht in seinen eigenen Quellordner installiert. Existiert der Zielpfad bereits als Datei, bricht das Skript mit einer Fehlermeldung ab.

Das Skript benötigt `python3`. Es ergänzt eine vorhandene `AGENTS.md` um einen markierten Kit-Abschnitt. Regeln, Workflow und Vorlagen liegen unter `.codex/rules/`, Skills unter `.codex/skills/`; Skills werden zusätzlich nach `.agents/skills/` kopiert, damit Codex sie erkennt.

## Kit in einem Projekt aktualisieren

Führe denselben Installationsbefehl erneut mit dem Projektpfad aus. Die Kit-Version steht in `install.py`; die installierte Version und Prüfsummen der Kit-Dateien stehen im Projekt unter `.codex/ai-engineering/install-manifest.json`. Ein Update ist nur möglich, wenn die Version des Kits größer ist als die installierte Version. Für jede veröffentlichte Kit-Änderung muss `KIT_VERSION` in `install.py` erhöht werden; verwendet wird das Format `MAJOR.MINOR.PATCH`.

Bei versionierten Installationen prüft das Skript die zuvor installierten Kit-Dateien und den markierten Abschnitt in `AGENTS.md`. Lokal geänderte oder fehlende Kit-Dateien und Kollisionen mit neuen Kit-Dateien führen vor dem Update zu einem Fehler mit Angabe der Pfade. Entfernte Kit-Dateien werden gelöscht, sofern sie unverändert sind. Andere Projektdateien, eigene Skills, `.codex/idea/idea.md`, `.codex/PROJECT.md` und Inhalte außerhalb des markierten `AGENTS.md`-Abschnitts bleiben erhalten. Bei einem Fehler während der Dateischreibvorgänge versucht das Skript, bereits geänderte Dateien wiederherzustellen; das Manifest mit der neuen Version wird zuletzt geschrieben.

Bei einem Update wird eine bestehende `.codex/IDEA.md` nach `.codex/idea/idea.md` kopiert; das Original bleibt erhalten. Sind beide Dateien bereits ohne nachgewiesene Übernahme vorhanden, bricht das Update zum Abgleich ab. Nach der Übernahme kann die neue Idee bearbeitet werden; Änderungen am alten Original führen bei späteren Updates zu einem Konflikt. Der Ordner `.codex/idea/` und seine Bilder bleiben bei Updates erhalten.

Bei Projekten **ohne Installationsmanifest** werden gleichnamige Kit-Dateien und der markierte Abschnitt in `AGENTS.md` ohne Konfliktprüfung überschrieben. Andere Dateien bleiben erhalten. Da bei solchen älteren Installationen eine Bestandsliste fehlt, werden veraltete Kit-Dateien mit anderen Namen nicht automatisch entfernt. Sichere lokale Anpassungen an Kit-Dateien vor dieser erstmaligen Übernahme.

Bei einer neuen Idee fragt das Skript interaktiv zuerst nach dem Projekt- oder App-Namen und danach nach einer ersten Projektbeschreibung. Der Name kann offen bleiben. Beide Angaben werden als ursprüngliche Idee unter `.codex/idea/idea.md` gespeichert. Als Orientierung nennt die Vorlage mögliche Inhalte wie Projektziel, Plattform und Frontend-Technologie (z. B. Next.js oder Angular), Anwendungsstruktur, Systemdesign, Referenzprodukt, Nutzer, Monetarisierung, Integrationen und Datenbankstrukturen. Bei nicht-interaktiver Ausführung wird dort eine ausfüllbare Vorlage mit diesen Hinweisen angelegt. Vorhandene Ideen bleiben erhalten.

Nach der Installation kannst du `.codex/idea/idea.md` vor `$project-init` weiterbearbeiten und Referenzbilder in `.codex/idea/` oder dessen Unterordnern ablegen. `$project-init` berücksichtigt alle dort abgelegten Bilder, auch ohne Verweis in der Idee. Optionale Verweise, zum Beispiel `![Startseite](startseite.png)`, können ihren Zusammenhang erläutern. Nicht lesbare Bilder oder fehlende Bildwerkzeuge spricht der Agent an.

Der erste Agent, der danach im Projekt arbeitet, prüft den Git-Status und folgt `$git-workflow-and-versioning`: Er initialisiert ein eigenständiges Projekt mit `git init`, falls noch kein übergeordnetes Repository zuständig ist, und erstellt nach Prüfung der Dateien den initialen Commit. In einem bestehenden Repository mit Historie bleiben fremde Änderungen unberührt; es wird kein verschachteltes Repository angelegt.

Für Commits benötigt Git einen Namen und eine E-Mail-Adresse. So richtest du sie für alle Projekte auf deinem Rechner ein:

```sh
git config --global user.name "Vorname Nachname"
git config --global user.email "name@example.com"
```

## Projektarbeit nach der Installation starten

Das Installationsskript startet keinen Agenten. Öffne nach erfolgreicher Installation das Zielprojekt in Codex oder starte eine Codex-Sitzung im Zielverzeichnis. Ergänze bei Bedarf die ursprüngliche Idee in `.codex/idea/idea.md`. Die installierte `AGENTS.md` verweist für eine neue oder noch unklare Projektidee auf `$project-init`; spätere neue Funktionen in etablierten Projekten beginnen mit `$project-add-feature`.

Gib dem Agenten anschließend beispielsweise diesen Auftrag:

> Beginne mit `$project-init` die Arbeit an diesem Projekt und prüfe zuerst Git gemäß dem installierten Git-Workflow. Nutze `.codex/idea/idea.md` als ursprüngliche Projektidee.

Der erste Agent prüft Git wie oben beschrieben. `$project-init` liest `.codex/idea/idea.md`, klärt bei Bedarf die Absicht mit `$project-interview` und nutzt für eine noch offene Ideenschärfung `$project-idea-refine`. Dieser erstellt nach der Abstimmung die konkrete Ausarbeitung in `.codex/PROJECT.md` und verweist auf die erhaltene ursprüngliche Idee. Ist die Ideenschärfung bereits abgeschlossen, übernimmt `$project-init` das Ergebnis ohne Wiederholung. Eine vorhandene Projektdatei wird vor Änderungen gelesen und abgeglichen. Anschließend ergänzt `$project-init` nur noch fehlende Angaben für Produktvision, Designrichtung und Prioritäten und legt die Ergebnisse dem Nutzer zur Bestätigung vor. Für die vereinbarte Aufgabe folgen `$spec-driven-development` und `$project-feature-planning`; danach die vereinbarte Umsetzung und passende Verifikation. Die [Skill-Auswahl](.codex/rules/references/skill-auswahl.md) hilft auch bei späteren Aufgaben, ohne das Projekt erneut zu initialisieren.

## Features und Änderungen einpflegen

### Neues Feature beschreiben

Öffne das bestehende Projekt in Codex und beschreibe die gewünschte Funktion, zum Beispiel:

> Nutze `$project-add-feature`: Nutzer sollen ihre Termine als Datei exportieren können.

Du kannst die Idee auch in einer vorhandenen Datei beschreiben und deren Pfad nennen. Der Skill liest den Projektkontext, stellt bei Bedarf gezielte Rückfragen und gleicht die Idee mit gespeicherten Features ab. Er berücksichtigt offene Features und Dateien mit unbekanntem Status sowie bei Bedarf bereits umgesetztes Verhalten. Mögliche Widersprüche, Ersetzungen, Überschneidungen und Abhängigkeiten werden benannt; wesentliche Konflikte werden mit dir geklärt.

Nach deiner Bestätigung übergibt der Skill automatisch an `$spec-driven-development`. Die Feature-Beschreibung und die überprüfbare Spec einschließlich Abnahmekriterien und Ergebnis des Abgleichs stehen gemeinsam in einer Markdown-Datei unter `features/`. Danach endet der Auftrag. Planung und Umsetzung startest du mit einem weiteren Auftrag, zum Beispiel:

> Plane die Umsetzung von `features/TERM_01_termine-exportieren.md` mit `$project-feature-planning`.

Der Implementierungsplan wird dabei als eigener Abschnitt in dieser Feature-Datei ergänzt. Eine separate Plandatei unter `.codex/` ist dafür nicht vorgesehen; die Spec und ihr Frontmatter bleiben erhalten.

### Dateiname und Status

Ein Dateiname wie `features/TERM_01_termine-exportieren.md` enthält ein Bereichskürzel, eine mindestens zweistellige Nummer und ein erkennbares Ziel. Der Skill verwendet ein passendes vorhandenes Kürzel oder bestimmt ein neues und wählt eine freie Nummer. Jede neue Feature-Idee erhält eine eigene Datei, auch wenn sie ein bestehendes Feature erweitert.

Jede neue Feature-Datei erhält YAML-Frontmatter, zum Beispiel:

```yaml
---
id: TERM_01
title: Termine exportieren
status: planned
create_at: "2026-12-03T14:30:00+01:00"
implemented_at: null
---
```

`create_at` hält den tatsächlichen Erstellungszeitpunkt mit Zeitzone fest und bleibt unverändert. Nach vollständiger Umsetzung und erfolgreicher Prüfung aller anwendbaren Abnahmekriterien werden `status` auf `implemented` und `implemented_at` auf den tatsächlichen Abschlusszeitpunkt gesetzt. Solange Kriterien offen oder ungeprüft sind, bleibt der Status `planned`. Bei älteren Dateien ohne Metadaten wird der Status nicht geraten und kein Erstellungszeitpunkt erfunden.

### Bestehendes Feature ändern

Beschreibe eine neue Erweiterung mit `$project-add-feature` und nenne die zugehörige bestehende Feature-Datei. Beispielsweise:

> Nutze `$project-add-feature`: Erweitere `features/TERM_01_termine-exportieren.md` um den Export als CSV.

Der Agent liest die vorhandene Spec und den relevanten Code, klärt wesentliche offene Fragen und erstellt eine neue Spec mit eigener ID und einem Verweis auf das ursprüngliche Feature. Der Status `implemented` und der Abschlusszeitpunkt der ursprünglichen Spec bleiben unverändert. Die neue Spec beginnt mit `status: planned` und `implemented_at: null`. Korrekturen oder Präzisierungen einer bereits erfassten Idee können weiterhin in deren bestehender Spec erfolgen; dafür kann `$spec-driven-development` direkt genutzt werden.


## Ablauf

1. **Specify:** Ziel, Nutzer, Kontext, Grenzen und Abnahmekriterien festhalten.
2. **Plan:** Die Spec in kleine, überprüfbare Arbeitspakete und Risiken übersetzen.
3. **Implement:** Änderungen entlang des Plans umsetzen; Abweichungen in Spec/Plan dokumentieren.
4. **Verify:** Abnahmekriterien gegen die Implementierung prüfen und offene Punkte benennen.

Für kleine, eindeutige Aufgaben kann Codex Spec und Plan knapp halten. Bei Änderungen mit mehreren Komponenten, unklaren Anforderungen oder hohem Risiko wird vor der Implementierung eine explizite Spec erwartet. Der Workflow ist ein Entscheidungsrahmen, kein bürokratisches Gate.

## Inhalt

- `.codex/idea/idea.md` – ursprüngliche Projektidee (wird vom Installer angelegt)
- `.codex/PROJECT.md` – mit `$project-idea-refine` konkretisierte Projektbeschreibung mit Bezug auf die ursprüngliche Idee
- `.codex/agents/` – projektbezogene Agentenprofile für Exploration, Planung, Umsetzung, Review und Backend-Arbeit
- `.codex/rules/WORKFLOW.md` – Phasen, Übergänge und Artefakte
- `.codex/rules/RULES.md` – projektweite Arbeitsregeln
- `.codex/rules/DELEGATION.md` – Delegationskriterien, Auftragsübergabe, Berechtigungsgrenzen und Ergebniskontrolle
- `.codex/rules/ARCHITECTURE.md` und die beiden Architekturdiagramme – Referenzarchitekturen für native Apple-Apps und Web-Apps
- `.codex/rules/templates/` – Spec-, Plan-, Verifikations- und Backend-Entscheidungsvorlagen
- `.codex/ai-engineering/references/` – gemeinsame Checklisten und Referenzen, deren Pfade vom Projektstamm ausgehen
- `.codex/skills/` – Projektinitialisierung, Setup-Verifikation, Git-Skill, Spec-/Planungs-, Supabase-, NestJS/PostgreSQL-, C#/SQL-Server- und SQLite-Datenspeicher-Skills, DSGVO- und Deploy-Skills, Entwicklungs-Skills für SwiftUI, Next.js und Angular sowie gemeinsame UI-Accessibility- und UI-Verifikations-Skills
- `$project-init` – Discovery-Interview, Produktvision, priorisierte Feature-Map und Design-System vor der Implementierung
- `$project-add-feature` – Feature-Ideen klären, mit vorhandenen Features abgleichen und als Spec ablegen
- `install.py` – versionierte Installation und konfliktbewusste Aktualisierung

Nach Installation kann ein Skill mit `$project-init`, `$project-add-feature`, `$spec-driven-development`, `$project-feature-planning`, `$project-verify-setup` oder `$implementation-review` aufgerufen werden.

`$spec-driven-development` nutzt EPIC als an Umfang und Risiko angepasste Hilfe zum Erstellen und Prüfen von Anforderungen. Für größere Vorhaben verbindet der Ablauf Anforderungen, Plan und Nachweise; das vertiefte Review und eine optionale Bewertung sind in der [EPIC-Referenz](.codex/skills/spec-driven-development/references/epic.md) beschrieben. Kleine eindeutige Änderungen bleiben kompakt.

## Lizenz und Änderungen

Das Kit steht unter der [MIT-Lizenz](LICENSE). Wichtige Änderungen sind im [Changelog](CHANGELOG.md) dokumentiert.

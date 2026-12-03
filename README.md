# AI Engineering Kit für Codex

Ein projektübergreifend wiederverwendbares Spec-Driven-Development-Kit. Die Paketdateien liegen im Verzeichnis `.codex`; nach der Installation enthält das Zielprojekt dort die Unterordner `agents`, `rules` und `skills`. Das Installationsskript kopiert die Skills zusätzlich an Codex' projektweiten Skill-Erkennungspfad `.agents/skills` und ergänzt `AGENTS.md` um einen kurzen Verweis auf die Kit-Regeln.

## Installation in einem Codex-Projekt

Führe das Installationsskript aus dem Kit-Ordner aus und gib den gewünschten Ziel-Projektordner als Argument an. Der Ordner wird angelegt, falls er noch nicht existiert:

```sh
bash install.sh /pfad/zum/projekt
```

Beispiel:

```sh
bash install.sh "$HOME/Projects/mein-projekt"
```

Ohne genau einen Zielpfad bricht das Skript mit einer Verwendungshilfe ab. Das Kit wird nicht in seinen eigenen Quellordner installiert. Existiert der Zielpfad bereits als Datei, bricht das Skript mit einer Fehlermeldung ab.

Das Skript fügt einer vorhandenen `AGENTS.md` einen markierten Kit-Abschnitt hinzu und installiert Skills ohne vorhandene gleichnamige Skills zu überschreiben. Bei Namenskonflikten bricht es ab und nennt die betroffenen Pfade. Regeln, Workflow und Vorlagen liegen unter `.codex/rules/`, Skills unter `.codex/skills/`; Skills werden zusätzlich nach `.agents/skills/` kopiert, damit Codex sie erkennt.

Nach der Installation fragt das Skript interaktiv nach einer ersten Projektbeschreibung und speichert sie als ursprüngliche Idee unter `.codex/IDEA.md`. Als Orientierung nennt es mögliche Inhalte wie Projektziel, Plattform und Frontend-Technologie (z. B. Next.js oder Angular), Anwendungsstruktur, Systemdesign, Referenzprodukt, Nutzer, Monetarisierung, Integrationen und Datenbankstrukturen. Bei nicht-interaktiver Ausführung wird dort eine ausfüllbare Vorlage mit diesen Hinweisen angelegt.

Der erste Agent, der danach im Projekt arbeitet, prüft den Git-Status und folgt `$git-workflow-and-versioning`: Er initialisiert ein eigenständiges Projekt mit `git init`, falls noch kein übergeordnetes Repository zuständig ist, und erstellt nach Prüfung der Dateien den initialen Commit. In einem bestehenden Repository mit Historie bleiben fremde Änderungen unberührt; es wird kein verschachteltes Repository angelegt.

Für Commits benötigt Git einen Namen und eine E-Mail-Adresse. So richtest du sie für alle Projekte auf deinem Rechner ein:

```sh
git config --global user.name "Vorname Nachname"
git config --global user.email "name@example.com"
```

## Projektarbeit nach der Installation starten

Das Installationsskript startet keinen Agenten. Öffne nach erfolgreicher Installation das Zielprojekt in Codex oder starte eine Codex-Sitzung im Zielverzeichnis. Ergänze bei Bedarf die ursprüngliche Idee in `.codex/IDEA.md`. Die installierte `AGENTS.md` verweist für eine neue oder noch unklare Projektidee auf `$project-init`; spätere neue Funktionen in etablierten Projekten beginnen mit `$project-add-feature`.

Gib dem Agenten anschließend beispielsweise diesen Auftrag:

> Beginne mit `$project-init` die Arbeit an diesem Projekt und prüfe zuerst Git gemäß dem installierten Git-Workflow. Nutze `.codex/IDEA.md` als ursprüngliche Projektidee.

Der erste Agent prüft Git wie oben beschrieben. `$project-init` liest `.codex/IDEA.md`, klärt bei Bedarf die Absicht mit `$project-interview` und nutzt für eine noch offene Ideenschärfung `$project-idea-refine`. Dieser erstellt nach der Abstimmung die konkrete Ausarbeitung in `.codex/PROJECT.md` und verweist auf die erhaltene ursprüngliche Idee. Ist die Ideenschärfung bereits abgeschlossen, übernimmt `$project-init` das Ergebnis ohne Wiederholung. Eine vorhandene Projektdatei wird vor Änderungen gelesen und abgeglichen. Anschließend ergänzt `$project-init` nur noch fehlende Angaben für Produktvision, Designrichtung und Prioritäten und legt die Ergebnisse dem Nutzer zur Bestätigung vor. Für die vereinbarte Aufgabe folgen `$spec-driven-development` und `$project-feature-planning`; danach die vereinbarte Umsetzung und passende Verifikation. Die [Skill-Auswahl](.codex/rules/references/skill-auswahl.md) hilft auch bei späteren Aufgaben, ohne das Projekt erneut zu initialisieren.

## Features und Änderungen einpflegen

### Neues Feature beschreiben

Öffne das bestehende Projekt in Codex und beschreibe die gewünschte Funktion, zum Beispiel:

> Nutze `$project-add-feature`: Nutzer sollen ihre Termine als Datei exportieren können.

Du kannst die Idee auch in einer vorhandenen Datei beschreiben und deren Pfad nennen. Der Skill liest den Projektkontext, stellt bei Bedarf gezielte Rückfragen und gleicht die Idee mit gespeicherten Features ab. Er berücksichtigt offene Features und Dateien mit unbekanntem Status sowie bei Bedarf bereits umgesetztes Verhalten. Mögliche Widersprüche, Ersetzungen, Überschneidungen und Abhängigkeiten werden benannt; wesentliche Konflikte werden mit dir geklärt.

Nach deiner Bestätigung übergibt der Skill automatisch an `$spec-driven-development`. Die Feature-Beschreibung und die überprüfbare Spec einschließlich Abnahmekriterien und Ergebnis des Abgleichs stehen gemeinsam in einer Markdown-Datei unter `features/`. Danach endet der Auftrag. Planung und Umsetzung startest du mit einem weiteren Auftrag, zum Beispiel:

> Plane die Umsetzung von `features/TERM_01_termine-exportieren.md` mit `$project-feature-planning`.

### Dateiname und Status

Ein Dateiname wie `features/TERM_01_termine-exportieren.md` enthält ein Bereichskürzel, eine mindestens zweistellige Nummer und ein erkennbares Ziel. Der Skill verwendet ein passendes vorhandenes Kürzel oder bestimmt ein neues und wählt eine freie Nummer. Eine bereits vorhandene Datei für dasselbe Feature wird geprüft und gezielt fortgeschrieben.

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

Nenne bei einem Update die bestehende Feature-Datei und beschreibe, was sich ändern soll. Beispielsweise:

> Nutze `$spec-driven-development`, um `features/TERM_01_termine-exportieren.md` zu prüfen und um den Export als CSV zu ergänzen.

Der Agent liest die vorhandene Spec und den relevanten Code, klärt wesentliche offene Fragen und aktualisiert die Anforderungen passend zum Auftrag. Bereits vorhandene Inhalte und Entscheidungen werden berücksichtigt; `create_at` bleibt erhalten. Bei einer eigenständigen neuen Funktion kannst du stattdessen `$project-add-feature` verwenden. Kleine, eindeutige Änderungen können auch knapp behandelt werden.

Das Installationsskript aktualisiert ein bereits installiertes Kit nicht automatisch: Bei vorhandenen Kit-Dateien oder dem markierten Abschnitt in `AGENTS.md` bricht es ab, statt sie zu überschreiben.

## Ablauf

1. **Specify:** Ziel, Nutzer, Kontext, Grenzen und Abnahmekriterien festhalten.
2. **Plan:** Die Spec in kleine, überprüfbare Arbeitspakete und Risiken übersetzen.
3. **Implement:** Änderungen entlang des Plans umsetzen; Abweichungen in Spec/Plan dokumentieren.
4. **Verify:** Abnahmekriterien gegen die Implementierung prüfen und offene Punkte benennen.

Für kleine, eindeutige Aufgaben kann Codex Spec und Plan knapp halten. Bei Änderungen mit mehreren Komponenten, unklaren Anforderungen oder hohem Risiko wird vor der Implementierung eine explizite Spec erwartet. Der Workflow ist ein Entscheidungsrahmen, kein bürokratisches Gate.

## Inhalt

- `.codex/IDEA.md` – ursprüngliche Projektidee (wird vom Installer angelegt)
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
- `install.sh` – idempotente, konfliktbewusste Integration

Nach Installation kann ein Skill mit `$project-init`, `$project-add-feature`, `$spec-driven-development`, `$project-feature-planning`, `$project-verify-setup` oder `$implementation-review` aufgerufen werden.

`$spec-driven-development` nutzt EPIC als an Umfang und Risiko angepasste Hilfe zum Erstellen und Prüfen von Anforderungen. Für größere Vorhaben verbindet der Ablauf Anforderungen, Plan und Nachweise; das vertiefte Review und eine optionale Bewertung sind in der [EPIC-Referenz](.codex/skills/spec-driven-development/references/epic.md) beschrieben. Kleine eindeutige Änderungen bleiben kompakt.

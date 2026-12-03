---
name: project-add-feature
description: Erfasst und klärt neue Feature-Ideen in bestehenden Projekten, gleicht sie mit vorhandenen Features ab und übergibt sie zur Spec-Erstellung.
---

# Neues Feature aufnehmen

Nutze diesen Skill für eine neue Feature-Idee oder Funktion in einem bestehenden Projekt. Eine neue, noch unklare Produktidee gehört zu `$project-init`. Lies Projektanweisungen, `.codex/PROJECT.md`, Produktunterlagen, vorhandene Feature-Map und relevante Codebereiche, soweit vorhanden. Bewahre bestätigte Entscheidungen und frage nicht erneut nach bereits Geklärtem.

## Idee und vorhandene Features prüfen

1. Nimm die Beschreibung aus dem Auftrag oder einer angegebenen Datei auf. Kläre mit gezielten Rückfragen nur wesentliche Lücken zu Ziel, Nutzen, Nutzern, Ablauf, Umfang, Ausnahmen und Grenzen. Triff für unwesentliche Lücken kenntlich gemachte Annahmen.
2. Lies vorhandene Feature- und Spec-Dateien unter `features/`, einschließlich Unterverzeichnissen, sofern vorhanden. Beziehe nicht umgesetzte Features (`status: planned`) und Features mit fehlendem, unbekanntem oder unlesbarem Status in den Abgleich ein; behaupte für Letztere keinen Umsetzungsstand. Berücksichtige umgesetzte Features und den relevanten Code, soweit ihr Verhalten betroffen ist. Ein Index oder eine Feature-Map ist eine Übersicht und keine einzelne Feature-Spec.
3. Vergleiche Ziele, Verhalten, Umfang und relevante Kriterien auf Widersprüche, gegenseitigen Ausschluss, Aufhebung, Ersetzung, Überschneidungen und Abhängigkeiten. Nenne betroffene Dateien und konkrete Auswirkungen. Kläre wesentliche Konflikte mit dem Nutzer, bevor du fortfährst; ändere oder entferne bestehende Features nicht eigenständig. Halte auch fest, wenn keine relevanten Konflikte gefunden wurden oder der Abgleich mangels Unterlagen eingeschränkt ist.
4. Fasse Feature-Idee, Umfang, wichtige Annahmen und Ergebnis des Abgleichs kurz zusammen. Bitte um Bestätigung der Richtung und warte darauf. Ist eine Bestätigung im Auftrag oder Gespräch bereits eindeutig erfolgt, wiederhole sie nicht. Nach Bestätigung übergib automatisch an `$spec-driven-development`; übernimm bereits geklärte Antworten ohne erneutes Interview.

## Feature-Datei und Übergabe

Erstelle für jede neue Feature-Idee eine eigene maßgebliche Markdown-Datei unter `features/`, auch wenn sie ein bereits bestehendes oder umgesetztes Feature erweitert. Lies die betroffene Spec und verweise in der neuen Datei auf deren ID und Pfad sowie die fachliche Beziehung oder Abhängigkeit. Der Status `implemented` und `implemented_at` der ursprünglichen Spec bleiben unverändert; setze sie niemals wegen einer Erweiterung auf `planned` zurück. Die neue Spec erhält eigene ID, `status: planned` und `implemented_at: null`. Korrigiere oder konkretisiere eine bestehende Spec nur, wenn der Auftrag dieselbe bereits erfasste Idee präzisiert und keine neue Feature-Idee beschreibt; vermeide dann ein Duplikat. Lege das Verzeichnis bei Bedarf an. Der Name lautet `BEREICH_01_ziel.md` mit Unterstrich zwischen Nummer und Ziel, zum Beispiel `TERM_01_termine-exportieren.md`: Nutze ein kurzes, verständliches Großbuchstaben-Kürzel, eine mindestens zweistellige Nummer und ein aussagekräftiges Ziel in kleingeschriebener Bindestrich-Schreibweise. Nutze ein fachlich passendes vorhandenes Bereichskürzel; anderenfalls bestimme selbstständig ein neues. Prüfe existierende IDs und Dateinamen und wähle für den Bereich die nächste freie Nummer, ohne Dateien zu überschreiben.

Setze beim erstmaligen Anlegen YAML-Frontmatter mit der tatsächlichen lokalen Zeit einschließlich UTC-Offset als ISO-8601-Zeitstempel. Ermittle die aktuelle Zeit aus der Laufzeitumgebung und erfinde sie nicht. Quote Zeitstempel als Strings:

```yaml
---
id: TERM_01
title: Termine exportieren
status: planned
create_at: "2026-12-03T14:30:00+01:00"
implemented_at: null
---
```

Die ID entspricht Kürzel und Nummer im Dateinamen. `create_at` bleibt bei späteren Änderungen unverändert; `implemented_at` bleibt bis zur nachgewiesenen vollständigen Umsetzung `null`. Die Feature-Beschreibung und die mit `$spec-driven-development` erstellte Spec einschließlich Abnahmekriterien, Annahmen und Ergebnis des Feature-Abgleichs stehen in derselben Datei. Bewahre vorhandenes Frontmatter und Projektinhalte; bei älteren Specs ohne Metadaten Status nicht raten oder nachträglich ein Erstellungsdatum erfinden.

Die Übergabe an `$spec-driven-development` erfolgt nach Bestätigung automatisch und verwendet diese Datei als Ziel. Der Auftrag endet nach der fertigen Spec und dem Bericht ihres Pfads und offener Punkte. Beginne keine Implementierungsplanung und keine Umsetzung ohne entsprechenden weiteren Auftrag. Wird später ein Plan beauftragt, ergänze ihn mit `$project-feature-planning` als Abschnitt in derselben Feature-Datei; lege dafür keine weitere Plandatei unter `.codex/` an.

---
name: project-feature-planning
description: Übersetzt eine abgestimmte Spec in einen umsetzbaren, kriteriumsbezogenen Plan unter Berücksichtigung der vorhandenen Codebasis.
---

# Feature Planning

Nutze diesen Skill, wenn eine Spec in konkrete Umsetzungsschritte überführt werden soll.

1. Lies Projektanweisungen, die Spec, `.codex/rules/WORKFLOW.md` und `.codex/rules/RULES.md`. Bei nativen Apple-Apps oder Web-Apps berücksichtige zusätzlich `.codex/rules/ARCHITECTURE.md`.
2. Prüfe die relevanten Module, Tests, Architektur und vorhandenen Konventionen. Stütze Datei- und Technikvorschläge auf diese Prüfung.
3. Zerlege die Arbeit in kleine Schritte mit klaren Ergebnissen. Verknüpfe jeden Schritt mit Spec-Kriterien und geeigneter Verifikation. Nutze bei größeren oder komplexen Vorhaben `$project-plan-and-tasks`, um denselben maßgeblichen Plan detaillierter zu zerlegen und Abhängigkeiten zu ordnen.
4. Notiere Abhängigkeiten, Risiken und noch offene Entscheidungen. Schlage keine unnötige Generalisierung vor.
5. Liegt die Feature-Spec als Markdown-Datei unter `features/`, ergänze den maßgeblichen Implementierungsplan als eigenen Abschnitt `## Implementierungsplan` in genau dieser Datei. Bewahre Spec, Frontmatter, Feature-Status und vorhandene Inhalte. Erstelle dafür keine zweite Plandatei unter `.codex/`. Existiert bereits ein Plan für dieses Vorhaben, lies und berücksichtige ihn; führe nicht unbemerkt einen zweiten maßgeblichen Plan oder Aufgabenstatus ein. Für andere Vorhaben nutze den vorhandenen Planungsort. Nutze `.codex/rules/templates/PLAN.md` als inhaltliche Vorlage, sofern das Projekt keine eigene Planstruktur hat. Halte Aufgaben und Status im Plan fest oder verlinke das vorhandene Aufgabensystem, ohne parallele Statuslisten zu führen. Schütze vorhandene Pläne und Aufgaben anderer Vorhaben.
   Bei einer relevanten Backend- oder Speicherentscheidung nutze `.codex/rules/templates/BACKEND-ENTSCHEIDUNG.md` oder vorhandene gleichwertige Architekturunterlagen und verlinke die Entscheidung im Plan. Kläre wesentliche offene Entscheidungen nach `.codex/rules/ARCHITECTURE.md` vor der Backend-Erstellung.
6. Bei nativen Apple-Apps und Web-Apps plane die zutreffenden technischen Entscheidungen und Plattformchecks aus `.codex/rules/ARCHITECTURE.md` ein.
7. Gib die Umsetzung erst frei, wenn die Startkriterien aus `.codex/rules/ARCHITECTURE.md` erfüllt oder begründet als Annahmen dokumentiert sind.
8. Prüfe rückwärts, ob alle Abnahmekriterien durch mindestens einen Schritt und einen Nachweis abgedeckt sind.
   Nutze bei mehrteiligen Vorhaben vorhandene stabile Anforderungskennungen oder führe sie in Abstimmung mit der Spec ein. Verknüpfe wesentliche Anforderungen mit Kriterien, zuständigen Schritten oder bestehenden Aufgaben und geplanten Prüfungen. Prüfe Begriffe, Schnittstellen, Abhängigkeiten und offene Entscheidungen über die Artefakte hinweg; kennzeichne nicht anwendbare Punkte und führe keinen zweiten Aufgabenstatus. Für ein vertieftes EPIC-Review nutze die [EPIC-Referenz](../spec-driven-development/references/epic.md).
9. Richte plattformspezifische Planung an `$app-dev-swiftui`, `$app-dev-nextjs` oder `$app-dev-angular` aus. Die Skills identifizieren zuerst Version, Zielplattform und vorhandene Muster. Bei neuen SwiftUI-Apps lies zusätzlich `$app-dev-swiftui` und dessen Referenz `references/projektstruktur.md` und übernimm die dort vorgegebene Ordnerstruktur mit konkreten Pfaden in den Implementierungsplan; ausdrücklich vereinbarte Abweichungen haben Vorrang. Bestehende Projektarchitekturen bleiben erhalten.
10. Wenn die Änderung personenbezogene Daten betrifft, berücksichtige `$dsgvo` für Datenflüsse, Zugriff, Aufbewahrung/Löschung und offene rechtliche oder organisatorische Entscheidungen.
11. Bei Release- oder Deployment-Arbeiten plane nach `$project-deploy`; erkenne dafür zuerst bestehende Umgebung, Provider, CI/CD und Rollback-Möglichkeiten.
12. Bei Supabase-Änderungen plane Datenmodell, Schema-Workflow, RLS/Grants und geeignete Datenbankchecks mit `$backend-dev-supabase`.
13. Bei NestJS-/PostgreSQL-Änderungen plane API-Module, Validierung, Authentifizierung/Autorisierung, Datenbankschema und Migrationen, Geheimnisverwaltung sowie die vereinbarte Swagger-Entscheidung mit `$backend-dev-nestjs-postgres`; falls bereitgestellt, plane Schutz und Prüfung der UI und des Dokuments.
14. Bei C#-/ASP.NET-Core- und SQL-Server-Änderungen plane API-Struktur, Authentifizierung/Autorisierung, Datenzugriff und Migrationen, die vereinbarte Swagger-Entscheidung sowie den gewählten Hostingbetrieb mit `$backend-dev-csharp-sqlserver`; falls bereitgestellt, plane Schutz und Prüfung der UI und des Dokuments.
15. Bei SQLite-Änderungen plane Datenbankort, Schema-/Migrationsworkflow, Haltbarkeit, konkurrierende Schreibzugriffe und — falls offlinefähig oder backendgekoppelt — Sync-Vertrag und Konfliktverhalten mit `$backend-dev-sqlite-data`.
16. Wenn lokale Laufzeit, CLI, Konfiguration oder Zielumgebung Voraussetzung sind, plane einen Setup-Readiness-Check mit `$project-verify-setup` ein.

Ergebnis: ein ausführbarer Plan, der die Spec abdeckt und die Verifikation mitplant.

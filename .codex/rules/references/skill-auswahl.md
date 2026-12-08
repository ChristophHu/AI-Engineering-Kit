# Skill-Auswahl

Wähle Skills anhand von Auftrag, Projektzustand und Plattform. Lies die jeweiligen Skill-Anweisungen und beachte bestehende Projektkonventionen. Die Übersicht ist eine Orientierung, keine Pflicht, alle aufgeführten Skills nacheinander auszuführen.

## Einstieg

- **Neues Projekt oder noch unklare Produktidee:** `$project-init` koordiniert den Einstieg. Es nutzt `$project-interview` und `$project-idea-refine` nur bei Bedarf, erhält `.codex/idea/idea.md` und übernimmt bereits abgeschlossene Ideenschärfung ohne Wiederholung.
- **Bestehendes Projekt mit neuer Feature-Idee oder Funktion:** Nutze `$project-add-feature` für Klärung, Abgleich und automatische Übergabe an `$spec-driven-development`. Die Spec liegt unter `features/`; der Ablauf endet dort. Planung und Umsetzung folgen bei gesondertem Auftrag. Eine erneute Projektinitialisierung ist nicht erforderlich. Für bestehende Specs, konkrete Änderungen und Reviews kann `$spec-driven-development` direkt genutzt werden.
- **Fehler, Review oder andere konkrete Aufgabe:** Wähle den passenden Skill direkt, beispielsweise `$code-debugging-and-error-recovery` oder `$code-review-and-quality`.

## Auswahl nach Aufgabe

| Aufgabe | Passende Skills |
| --- | --- |
| Qualitätsziele festlegen | `$constraint-driven-development`, wenn benötigt und noch nicht vereinbart |
| Kontext und belastbare Quellen | `$context-engineering`, `$source-driven-development` |
| Inkrementelle Umsetzung | `$implementation-incremental`, `$implementation-review` |
| Web-Oberfläche | `$app-dev-nextjs` oder `$app-dev-angular`; bei Bedarf `$frontend-ui-engineering` und `$frontend-design-accessibility` |
| Native Apple-Oberfläche | `$app-dev-swiftui`, `$frontend-design-accessibility` und bei iOS/iPadOS `$design-iso-native`; für macOS nur dessen passende plattformübergreifende Hinweise. Für neue SwiftUI-Apps die Projektstruktur-Referenz des SwiftUI-Skills bei Planung und Erstellung verbindlich berücksichtigen. |
| Backend und Schnittstellen | `$backend-api-and-interface-design` und je nach vereinbarter Architektur `$backend-dev-supabase`, `$backend-dev-nestjs-postgres`, `$backend-dev-csharp-sqlserver` oder `$backend-dev-sqlite-data` |
| Tests und Prüfung | `$test-driven-development` für passende Verhaltensänderungen; `$app-verify-ui` für plattformbezogene UI-Prüfung. `$test-browser-with-devtools` gilt für Web-Inhalte und setzt einen verfügbaren Server voraus. Native iOS-/iPadOS-Apps mit Simulator oder Gerät, macOS-Apps in der nativen Testumgebung prüfen. |
| Sicherheit, Datenschutz und Leistung | Bei Bedarf `$security-and-hardening`, `$dsgvo` oder `$performance-optimization` |
| Überprüfung und Vereinfachung | `$code-review-and-quality`, bei Bedarf `$doubt-driven-development` oder `$code-simplification` |
| Git und Versionierung | `$git-workflow-and-versioning` für Git-Bootstrap, sicheres Staging, Commits, Branches, Historie, Pull Requests und Versionierung. Projektkonventionen, vorhandene Änderungen und Autorisierung beachten. |
| Auslieferung und Betrieb | Nach Bedarf `$ci-cd-and-automation`, `$observability-and-instrumentation`, `$documentation-and-adrs`, `$deprecation-and-migration`, `$shipping-and-launch` oder `$project-deploy` |

## Arbeitsweise

- Trenne belegte Fakten, Entscheidungen und Annahmen. Kläre wesentliche Unklarheiten; bei geringfügigen Lücken arbeite mit nachvollziehbar benannten Annahmen weiter.
- Halte den vereinbarten Umfang ein und weise auf relevante Risiken und Zielkonflikte hin.
- Wähle Verifikation passend zu Änderung, Projekt und verfügbaren Werkzeugen. Berichte Ergebnisse und nicht ausgeführte Prüfungen; behaupte keine unbelegte Verifikation. Beachte die anwendbaren Punkte der `.codex/ai-engineering/references/definition-of-done.md`.
- Berücksichtige `.codex/rules/WORKFLOW.md`, `.codex/rules/DELEGATION.md` und die Projektanweisungen. Skills begründen keine zusätzliche Berechtigung für externe oder destruktive Aktionen.

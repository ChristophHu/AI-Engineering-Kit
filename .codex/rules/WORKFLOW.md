# Spec-Driven-Development Workflow

## Zweck

Anforderungen werden zuerst als überprüfbares gewünschtes Verhalten beschrieben. Planung, Implementierung und Verifikation bleiben nachvollziehbar mit dieser Absicht verbunden.

## Phasen

### 1. Specify

Bei App-Arbeiten erfasst die Spec mindestens die folgenden Punkte. Führe nicht relevante Punkte als „nicht relevant“ auf, statt sie stillschweigend auszulassen:

- **Problem und Nutzen:** Für wen ist die App gedacht und wozu dient sie? Was für ein konkretes Problem soll dabei behoben werden?
- **Ziel und Plattform:** Was soll die App zeigen oder tun? Für welche Geräte und Betriebssysteme ist sie bestimmt? Bei Apple-Apps die unterstützten Plattformen und iOS-/iPadOS-/macOS-Mindestversionen festhalten, soweit bekannt; bei Web-Apps relevante Browser und Zielgeräte.
- **Nutzerablauf und Verhalten:** Was sieht der Nutzer beim Start beziehungsweise beim Einstieg? Welche weiteren Zustände, Aktionen, Lade-, Leer- oder Fehlerfälle sind relevant?
- **Umfang:** Was gehört ausdrücklich zur Änderung, und was ist ausgeschlossen?
- **Abnahmekriterien:** Beobachtbare Aussagen, die sich anhand des Ergebnisses prüfen lassen.
- **Rahmenbedingungen:** Barrierefreiheit, Datenschutz, Berechtigungen, Daten und Integrationen, soweit für die App relevant.
- **Offene Fragen und Annahmen:** Unklarheiten mit ihrer Auswirkung benennen.

Trenne belegte Fakten von Annahmen. Kläre nur Fragen, deren Antwort die Lösung wesentlich verändern würde; arbeite bei geringfügigen Lücken mit ausdrücklich benannten Annahmen weiter. Beschreibe das gewünschte Verhalten, nicht die technische Implementierung.

Nutze die EPIC-Dimensionen passend zu Umfang und Risiko: Anforderungen eindeutig und einzeln formulieren, beobachtbare Prüfkriterien, Abhängigkeiten, Ausnahmen und offene Entscheidungen festhalten. Bei mehrteiligen Vorhaben verwende stabile Anforderungskennungen nach Projektkonvention, um Spec, Plan und Prüfungen zu verbinden. Für vertiefte Erstellung oder Prüfung siehe `.codex/skills/spec-driven-development/references/epic.md`; die 40 Praktiken sind keine starre Pflichtliste für jede Änderung.

**Ausgabe:** Für jede neue Feature-Idee, auch die Erweiterung eines bestehenden Features, eine eigene Spec unter `features/` nach den Datei- und Frontmatter-Vorgaben von `$project-add-feature`; Feature-Beschreibung und Spec stehen in derselben Datei. Verweise bei Erweiterungen auf die bestehende Spec und bewahre deren Umsetzungsstatus und Abschlusszeitpunkt. Für andere Aufgaben `SPEC.md` oder eine kompakte Spec im Aufgaben-/Planungsartefakt. Eine Spec beschreibt das Was und Warum, nicht vorschnell eine konkrete Implementierung.

### 2. Plan

Untersuche die vorhandene Architektur und Konventionen. Leite aus jedem Abnahmekriterium relevante Änderungen und Verifikationsschritte ab. Teile die Arbeit in kleine, logisch geordnete Schritte; notiere Abhängigkeiten, Risiken und betroffene Dateien, soweit bekannt. Plane keine unnötige Infrastruktur.

Prüfe über Spec, Plan und vorhandene Aufgaben hinweg einheitliche Begriffe, Kennungen und Schnittstellen. Verknüpfe wesentliche Anforderungen mit Kriterien, zuständigen Schritten und geplanten Prüfungen; reine Querschnitts- oder Verwaltungsaufgaben benötigen keine künstliche Zuordnung.

**Ausgabe:** Ein maßgeblicher Plan pro Vorhaben mit Schritten, Verifikation und Rückverfolgbarkeit zu den Kriterien. Liegt die Feature-Spec unter `features/`, steht der Implementierungsplan als eigener Abschnitt in derselben Datei; keine zusätzliche Plandatei unter `.codex/` anlegen. Für andere Vorhaben kann der Plan beispielsweise `PLAN.md` am bestehenden Planungsort sein. Aufgaben und Status können im Plan stehen; ein vorhandenes Aufgabensystem wird stattdessen verlinkt, ohne einen zweiten Aufgabenstatus zu pflegen. Nutze `$project-feature-planning` als Einstieg und bei Bedarf `$project-plan-and-tasks` zur detaillierten Zerlegung desselben Plans. Fremde Pläne und offene Aufgaben werden nicht überschrieben oder gelöscht; für ein neues Vorhaben kann ein eigener Plan am bestehenden Ort entstehen.

### 3. Implement

Setze den Plan inkrementell um. Nutze bestehende Muster und halte Änderungen im vereinbarten Umfang. Wenn Erkenntnisse Anforderungen oder Architektur verändern, aktualisiere Spec und Plan vor oder zusammen mit der Änderung. Berichte wesentliche Abweichungen und ihren Grund.

### 4. Verify

Prüfe jedes Abnahmekriterium anhand des Ergebnisses. Führe passende Tests, Builds, statische Prüfungen oder manuelle Checks aus, wenn sie zum Auftrag gehören oder für belastbare Verifikation nötig sind. Behaupte keine Prüfung, die nicht ausgeführt wurde. Melde offene Kriterien, Einschränkungen und relevante Risiken.

Ordne tatsächliche Nachweise bei vorhandenen Kennungen den Kriterien und bei Bedarf Aufgaben zu. Eine geplante Prüfung oder Fertigmeldung gilt nicht als bestandener Nachweis. Markiere nicht anwendbare EPIC-Praktiken getrennt von fehlenden Informationen.

**Ausgabe:** `VERIFICATION.md` oder eine knappe Prüfübersicht mit Kriterium, Nachweis und Status. Setze beim erstmaligen Abschluss geplanter Feature-Specs mit entsprechendem Frontmatter nach vollständiger Umsetzung und erfolgreicher Prüfung aller anwendbaren Kriterien `status: implemented` und `implemented_at` auf den tatsächlichen Abschlusszeitpunkt mit Zeitzone. Bewahre `create_at`; bei offenen oder ungeprüften Kriterien bleibt der bisherige geplante Status bestehen. Setze bereits umgesetzte Specs wegen einer Erweiterung niemals auf `planned` zurück und bewahre ihren Abschlusszeitpunkt.

## Übergabekriterien

- **Specify → Plan:** Die für die App relevanten Spec-Punkte sind beschrieben oder ausdrücklich als nicht relevant markiert; Abnahmekriterien sind beobachtbar und prüfbar; wesentliche Unklarheiten sind aufgelöst oder mit Auswirkung als Annahmen markiert.
- **Plan → Implement:** Schritte sind ausführbar und decken die Abnahmekriterien ab. Für native Apple-Apps und Web-Apps sind zusätzlich die Startkriterien aus `.codex/rules/ARCHITECTURE.md` erfüllt oder als Annahmen dokumentiert.
- **Implement → Verify:** Änderungen sind fertiggestellt; Abweichungen sind dokumentiert.
- **Verify → Abschluss:** Jedes Kriterium ist erfüllt, nicht erfüllt oder ausdrücklich als offen ausgewiesen. Für native Apple-Apps und Web-Apps sind zusätzlich die passenden Plattformchecks aus `.codex/rules/ARCHITECTURE.md` dokumentiert; nicht ausgeführte Checks und bekannte Einschränkungen sind genannt.

## Umfang passend wählen

- Triviale, lokale Änderung: Spec, Plan und Verifikation können als kurze Abschnitte in der Antwort geführt werden.
- Mehrteilige Funktion: eigene Spec unter `features/` mit Implementierungsplan als gesondertem Abschnitt derselben Datei.
- Riskante oder architekturprägende Änderung: Unsicherheiten, Migration, Kompatibilität und Rückweg ausdrücklich festhalten.

Nutze vorhandene Projektordner und Vorlagen, falls vorhanden. Lege keine parallele Dokumentationsstruktur an, wenn das Repository bereits eine passende hat.

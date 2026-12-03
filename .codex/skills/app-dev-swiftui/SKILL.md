---
name: app-dev-swiftui
description: Plant, erstellt, erweitert oder prüft native Apple-Apps mit SwiftUI unter Beachtung ihrer unterstützten Plattformen, Bereitstellungsziele und Projektkonventionen.
---

# SwiftUI-App-Entwicklung

Nutze diesen Skill für native Apple-Apps mit SwiftUI, einschließlich iOS, iPadOS und macOS. Beginne mit der abgestimmten Spec und dem Plan, sofern vorhanden; nutze bei größeren Aufgaben zuerst `$spec-driven-development` und `$project-feature-planning`.

## Neue SwiftUI-Projekte

Lies für die Planung und Erstellung einer neuen SwiftUI-App verpflichtend [Projektstruktur](references/projektstruktur.md). Verwende deren Ordnerstruktur als verbindliche Grundlage für den App-Quellcode und verankere sie mit konkreten Pfaden im Implementierungsplan. Lege die Grundbereiche beim Projektgerüst an und ordne neue Dateien nach ihrer Verantwortung ein. Ergänze Unterordner und Funktionen nur bei tatsächlichem Bedarf. Prüfe bei der Umsetzung die Dateizuordnung und Xcode-Target-Mitgliedschaft sowie den Build; dokumentiere nicht ausführbare Prüfungen. Eine ausdrücklich vereinbarte abweichende Projektstruktur hat Vorrang.

## Projekt vor Änderungen untersuchen

1. Lies die Projektanweisungen, `.codex/PROJECT.md` und, falls vorhanden, `docs/design-system.md`.
2. Untersuche das Xcode-Projekt oder den Workspace, Build-Konfiguration, Paketmanifest sowie relevante Quell- und Testdateien.
3. Ermittle unterstützte Apple-Plattformen, Bereitstellungsziele, Swift- und SDK-Versionen, App-Lebenszyklus, Navigation, Zustandsverwaltung, Persistenz und vorhandene Apple-Frameworks. Schließe aus SwiftUI nicht auf die Unterstützung sämtlicher Apple-Plattformen.
4. Beachte die Konventionen der Codebasis. Führe keine neue Architektur, Abhängigkeit, kein Framework und keine neue Betriebssystemmindestversion allein wegen verbreiteter SwiftUI-Muster ein.

## Projektmuster aus PolMan RS-DB

Die folgenden Referenzen stammen aus einer iOS-App. Für neue SwiftUI-Projekte gilt die Projektstruktur wie oben beschrieben; die übrigen Muster sind optionale Ausgangspunkte, kein vollständiges App-Gerüst. Bei bestehenden Apps prüfe zuerst die Ziel-App, ihr Deployment-Target sowie vorhandene Typen, Assets und Einstellungen. Übernimm nur benötigte Teile und integriere sie in die bestehende Architektur.

- Für neue Apps lies [Projektstruktur](references/projektstruktur.md) verpflichtend; bei bestehenden Apps nutze sie zur Einordnung, ohne deren Architektur ungefragt umzubauen.
- Für View-Modifier und ihre Abhängigkeiten lies [Extensions](references/extensions.md); Quelldateien liegen in [references/Extensions](references/Extensions).
- Für Einbindung und Zustand des Screenshot-Onboardings lies [Onboarding](references/onboarding.md); die Komponente liegt in [references/Onboarding](references/Onboarding).
- Für semantische Farben, Akzentwahl und Appearance lies [Farben](references/farben.md); Quelldateien und Farbassets liegen in [assets/AccentColor](assets/AccentColor) und [assets/Colors.xcassets](assets/Colors.xcassets).

Die Assets sind extrahierte Ausgangsversionen, keine universell einsetzbare Bibliothek. Passe App-Texte, Screenshots, Plattformverfügbarkeit und Target-Zugehörigkeit an. Prüfe Default-Werte, Farbkontrast, gespeicherte Indizes und Deployment-Target anhand der jeweiligen Referenz. Teste die betroffenen Ansichten und Abläufe im Zielprojekt.

Prüfe je Ziel-Target APIs, Imports und Asset-Zugehörigkeit. UIKit, `UIImage`, `UIApplication`, Bildschirmtastatur und iPhone-Rahmen sind nicht ohne Anpassung auf natives macOS übertragbar; verwende dort geeignete SwiftUI- oder AppKit-Alternativen und plattformgerechte Interaktionen. Ergänze keine Plattformunterstützung oder Onboarding-Funktion allein aufgrund der Vorlage. Prüfe Build und betroffene Abläufe für jedes tatsächlich unterstützte Ziel, soweit die Umgebung es ermöglicht.

## Planen und umsetzen

Berücksichtige für die jeweilige Funktion die relevanten Bereiche:

- Zusammensetzung von SwiftUI-Views, wiederverwendbare Komponenten und plattformgerechte Interaktionen
- Navigation, Zustandsverantwortung und Datenfluss nach vorhandenen Mustern
- asynchrone Arbeit mit Swift Concurrency einschließlich Actor-Isolation, Abbruch und Lebenszyklus
- Persistenz und Backend-Zugriff
- bei Bedarf lokale SQLite-Persistenz, Schemamigrationen, Datenschutz und Offline-Synchronisierung mit `$backend-dev-sqlite-data`
- Berechtigungen, ihr nutzerseitiger Zweck und erforderliche Nutzungsbeschreibungen
- App-Lebenszyklus, Hintergrundverhalten und plattformspezifische Systemintegration
- Accessibility-Beschriftungen, Fokus, Dynamic Type, Kontrast und relevante Eingabearten

Berücksichtige plattformspezifisches Verhalten, soweit relevant:

- **iPhone:** kompakte Layouts, Touch-Bedienung und bestehende Navigationsmuster.
- **iPad:** adaptive Layouts, Multitasking und Größenänderung, Tastatur- und Zeigereingabe sowie Navigation für größere Displays.
- **Mac:** Fenstergröße und Wiederherstellung, Menüs und Befehle, Tastaturkürzel, Zeigereingabe und macOS-Navigationskonventionen.

Dies sind Prüfpunkte und keine Pflichtfunktionen. Folge den Produktanforderungen und bestehenden Konventionen; ergänze Menüs, Mehrfensterverhalten oder Plattformunterstützung nur bei entsprechendem Projektbedarf.

Halte die bestehenden Grenzen zwischen UI, Anwendungsverhalten, Persistenz und Servicezugriff ein. Aktualisiere Spec oder Plan, wenn die Umsetzung eine notwendige Verhaltens- oder Architekturänderung ergibt.

## UI-Verifikation übergeben

Nutze bei UI-Änderungen `$frontend-design-accessibility` für eine gezielte Qualitätsprüfung und `$app-verify-ui` zur Auswahl und Dokumentation relevanter Prüfungen. Ziehe für SwiftUI-Oberflächen auf iOS und iPadOS zusätzlich `$design-iso-native` heran; bei macOS nutze daraus nur plattformübergreifend passende Hinweise. Beachte jeweils die unterstützten Betriebssystemversionen und bestehenden Projektkonventionen, insbesondere bei Liquid Glass. Halte das tatsächliche Bereitstellungsziel und die Verfügbarkeit von Simulator oder Gerät im Prüfplan fest; behaupte keine nicht ausgeführte Prüfung.

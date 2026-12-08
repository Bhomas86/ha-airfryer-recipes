# AGENTS.md – Airfryer Recipes (deutsche Fassung)

[Deutsch](AGENTS.de.md) | [English](AGENTS.md)

Diese Datei erläutert die verbindlichen Entwicklungsregeln für Codex und andere Agenten.
**Für Agenten ist die englische [AGENTS.md](AGENTS.md) maßgeblich.** Beide Fassungen müssen inhaltlich gleich bleiben. Vor jeder Aufgabe sind auch die [Anforderungen](docs/REQUIREMENTS.de.md) zu beachten.

## Zweisprachige Berichte und Dokumentation – verpflichtend

**Deutsch ist die Arbeitssprache des Projektverantwortlichen; Englisch dient der internationalen Community.**

- Jeder neue oder geänderte Projektbericht und jedes nicht programmatische Projektdokument wird **vollständig auf Deutsch und Englisch** bereitgestellt: `*.md` (Englisch) und `*.de.md` (Deutsch). Beide verlinken aufeinander.
- Das betrifft Anforderungen, Roadmap, Architekturentscheidungen, Testberichte, Testchecklisten, Issues, PR-Beschreibungen, Release Notes und Benutzerdokumentation.
- Bei Issues und Pull Requests steht **Deutsch zuerst**, danach die vollständig verständliche englische Fassung.
- Kommunikation mit dem Projektverantwortlichen vorzugsweise auf Deutsch. Technische Bezeichner und Quellcode-Kommentare dürfen Englisch sein. UI-Texte werden mit `en` und `de` bereitgestellt; **Englisch ist Standard/Fallback**.
- Änderungen an Dokumentation und Übersetzungen erfolgen immer gemeinsam im selben PR. Die inhaltliche Übereinstimmung ist Teil der Prüfung.
- Für kleine Übersetzungen und Berichte GPT-6.2 – niedrig nutzen; bei entsprechender Schwierigkeit oder entsprechendem Risiko gemäß der folgenden Richtlinie mittel oder hoch wählen.

## Modellrichtlinie – ausschließlich GPT-6.2

Ab 08.12.2026 (ersetzt die Modellwahl vom 29.10.2026) schreibt der Projektverantwortliche **ausschließlich GPT-6.2** vor. Unterschieden wird nur der Denkaufwand: **niedrig, mittel oder hoch** (englisch: **Low, Medium, High**). Diese Regel ersetzt die bisherige Modellrichtlinie.

| Modellkonfiguration | Einsatzzweck |
| --- | --- |
| **GPT-6.2 – niedrig** | Kleine Dokumentationsänderungen, Übersetzungen, Formatierung und einfache Wartung mit geringem Risiko |
| **GPT-6.2 – mittel** | **STANDARD für normale Entwicklung**. Abgegrenzte Funktionen, Python, normale Fehlerkorrekturen, Unit-Tests und Code Reviews |
| **GPT-6.2 – hoch** | Komplexe Architektur über mehrere Module, Home-Assistant-Async/Lifecycle, Migrationen, schwierige Fehlersuche, Sicherheit und Nebenläufigkeit |

Die Modellnamen stammen aus der Auswahl des Projektverantwortlichen. Ein Agent darf nicht behaupten, dass er das aktuell ausgewählte Modell automatisch sehen oder ändern kann.

### Pflichtprüfung vor jedem Aufgabenpaket

1. Umfang, Schwierigkeit, Sicherheitsrisiken und Unsicherheiten bewerten.
2. Kurz **Modellprüfung** ausgeben: empfohlene Stufe, Begründung und tatsächlich ausgewähltes Modell **nur, wenn zuverlässig bekannt**.
3. Wenn das aktuelle Modell nicht sichtbar ist, vor substanziellen Codeänderungen eine Bestätigung einholen. Eigentümerpräzisierung (2026-11-05): Bei jedem neuen Aufgabenpaket nach aktuellem Modell **und Denkstufe** fragen, wenn diese nicht auslesbar sind; nicht aus einer älteren Aufgabe ableiten. Nach Bestätigung innerhalb desselben Pakets weiterarbeiten.
4. Passt das gewählte Modell nicht, **vor Bearbeitung stoppen** und die kostengünstigste passende Stufe vorschlagen. Nicht stillschweigend umstellen oder weiterarbeiten.
5. Für jede Aufgabe **GPT-6.2** verwenden. Für einfache Aufgaben niedrig, für normale Entwicklung mittel und für komplexe oder sicherheitskritische Arbeiten hoch empfehlen.
6. Die empfohlene Stufe kurz begründen. Hoch ist eine zugelassene Aufwandsstufe und keine Ausnahme, die ein anderes Modell erfordert. Nie behaupten, die ausgewählte Stufe automatisch umzustellen.
7. Wenn sich der Aufgabenumfang oder das Risiko wesentlich ändert, erneut prüfen und nötigenfalls anhalten.

Beispiel:

```text
Modellprüfung
Aufgabe: JSON-Validierung und Unit-Tests für Rezepte entwickeln.
Empfehlung: GPT-6.2 – mittel (abgegrenzte Implementierung).
Ausgewählt: In dieser Umgebung nicht zuverlässig erkennbar.
Aktion: Modell vor der Implementierung bestätigen lassen.
```

## Architektur und Umfang

- Eigene Home-Assistant-Integration mit Domain `airfryer_recipes`.
- Rezepte sind **geräteunabhängig**; Gerät und Fach werden erst beim Senden gewählt.
- Lokale versionierte HA-Speicherung mit sicherer Migration.
- Rezeptvalidierung, Speicherung, Adapter/Gerätesteuerung und Frontend klar trennen.
- MVP mit einer Garphase, später erweiterbares Datenmodell.
- Geräte/Fähigkeiten möglichst automatisch erkennen; verifizierte Modellprofile als Fallback. Unbekannte Fähigkeiten nicht freischalten.
- Erster optionaler Adapter: **Airfryer Control**. Rezeptverwaltung muss ohne ihn funktionieren.
- SYNC/MATCH sind vorhandene Upstream-Aktionen; exakte Parameter und Geräteverhalten vor UI-Integration prüfen. Von normalen Fachbefehlen getrennt halten.
- Interaktives Gerätebild: Modellvorlagen, neutrales Fallback, eigenes Bild, Fächer über relative Koordinaten verschiebbar.
- Verwaltungsoberfläche für Admins getrennt von normaler Dashboard-Bedienung. **Berechtigungen serverseitig prüfen**.
- Englisch ist Standard/Fallback, Deutsch vollständig unterstützen, beide READMEs pflegen; benutzerdefinierte Rezeptnamen nicht automatisch übersetzen.
- Intern Celsius speichern, zur Anzeige umrechnen und gerätespezifische Grenzen vor Übertragung prüfen.

## Unverhandelbare Sicherheit

- **Nie einen Heizvorgang unbeabsichtigt aus der Ferne starten.** Geräteinterne Sperren und manuellen Start respektieren.
- Während aktiven Garens standardmäßig Änderungen sperren; eine Admin-Freigabe benötigt zusätzliche Bestätigung und Geräteunterstützung. Bei unbekanntem Status sperren.
- Keine Befehle nach Verbindungswiederherstellung nachholen oder automatisch erneut senden.
- Im Testmodus dürfen **serverseitig keinerlei reale Steuerbefehle** ausgeführt werden.
- Bei fehlendem/offline Adapter Rezeptbearbeitung erlauben, Gerätesteuerung deaktivieren und verständlich kennzeichnen.
- Keine Geheimnisse, Passwörter, Sessions, Kennungen oder Netzwerkadressen im öffentlichen Repository oder in Diagnosedaten. Diagnoseexport nur mit Positivliste und vorheriger Nutzerwarnung.

## Entwicklungsablauf

1. Neue Aufgaben auf Feature-Branches bearbeiten, PR erstellen; nicht direkt auf `main` schreiben.
2. Aufgaben begrenzen und zunächst die Modellprüfung ausgeben.
3. Tests parallel zur Implementierung schreiben, Geräteantworten simulieren; keine echten Gerätetests in GitHub-CI oder Cloud Codex.
4. Reale Tests ausschließlich lokal anhand der [Testcheckliste](docs/LOCAL_TEST_CHECKLIST.de.md). Cloud Codex arbeitet nur mit GitHub und erhält keinen Zugriff auf LAN, Proxmox oder VeSync-Geheimnisse.
5. Vor Abschluss Änderungen, **tatsächlich ausgeführte** Tests, nicht verfügbare Prüfungen, Risiken und lokale Testschritte berichten – vollständig Deutsch und Englisch.
6. Rezeptdaten und Wiederherstellbarkeit über Updates schützen.
7. Sämtliche Berichte, Issue-/PR-Texte, Release Notes, Dokumentation und sichtbaren UI-Funktionen zweisprachig pflegen.
8. Home-Assistant-Async-Regeln beachten; keine blockierenden Dateizugriffe im Event-Loop und keine Umgehung der Berechtigungen.
9. Entscheidungen unter `docs/REQUIREMENTS.md` / `docs/REQUIREMENTS.de.md` sowie Zeitplanung unter `docs/ROADMAP.md` / `docs/ROADMAP.de.md` festhalten. Geplante Funktionen nie als fertig bezeichnen.

**Releasefreigabe (2026-11-09):** Der Eigentümer erlaubt ausdrücklich PR #49 zusammenzuführen, finale Actions auszuführen und anschließend nach grünen Ergebnissen den Release-PR zusammenzuführen und stabile 0.1.0 zu veröffentlichen. Dies hebt die frühere Actions-Pause für dieses Releasepaket auf. Ein erneuter nativer Dateinamentest entfällt auf Eigentümerwunsch. Merge mit erwarteter SHA und Identität von geprüftem Dateibaum/Tag/Release prüfen. [Releasebedingungen](docs/reports/RELEASE_0_1_0.de.md).

**Aktuelle Eigentümervorgabe (30.10.2026): Für weitere Updates vorerst keine GitHub Actions auslösen; ausschließlich lokal prüfen. Diese Vorgabe hat Vorrang vor den nachfolgenden allgemeinen Budgetregeln. Bei späterer Veröffentlichung automatische PR-/Push-Läufe ebenfalls unterdrücken (z. B. `[skip ci]` im Commit); keine Workflows manuell starten.**

## GitHub-Actions-Budget (ab 30.10.2026)

**Eigentümervorgabe (02.11.2026): Nur die aktuelle Beta veröffentlicht lassen. Nach Veröffentlichung einer neuen Beta prüfen, dass Release/Tag auf den getesteten Commit zeigen, dann ältere veröffentlichte Beta-Releases als Entwurf setzen (`draft: true`). Tags, Commits und Assets erhalten; nichts löschen und stabile Releases nicht ändern. Scheitern Veröffentlichung/Prüfung, die vorherige Beta aktiv lassen. Abschließende Release-Liste prüfen. Gilt für dieses Repository und benötigt keine erneute Erlaubnisfrage.**

- GitHub Actions sparsam nutzen; das verfügbare Kontingent ist begrenzt.
- Während der Entwicklung zuerst gezielte lokale Prüfungen ausführen, Änderungen bündeln und nur kleine, relevante automatische Jobs nutzen.
- Reine Dokumentationsänderungen starten keine Code-, HACS- oder Hassfest-Läufe. Überholte Läufe desselben Branches abbrechen.
- Die vollständige Python-Matrix und umfassende Validierungen am Ende eines größeren Abschnitts bzw. vor einer Freigabe ausführen. Keine unveränderten Prüfungen ohne neuen Grund wiederholen.
- Keine automatischen Doppelprüfungen für denselben Stand bei PR und anschließendem Merge. Erforderliche Sicherheits- und Release-Prüfungen bleiben verpflichtend; ihren Umfang passend zum Abschnitt planen.
- Vollständige Offline-Prüfung: Workflow „Offline unit tests“ manuell mit `full_suite=true`. HACS/Hassfest bei relevanten Metadatenänderungen oder über den manuellen Workflow „Home Assistant and HACS validation“.
- Ein abgeschlossener Abschnitt kann die vollständige Matrix im einmaligen PR-Lauf mit `[full-ci]` im PR-Titel anfordern. Das vermeidet einen separaten doppelten Lauf vor einer Beta; die Kennzeichnung nicht für Zwischenschritte verwenden.

## Referenzen

- Home-Assistant-Entwicklerdokumentation: https://developers.home-assistant.io/
- Airfryer Control: https://github.com/misterm2310/airfryer-control

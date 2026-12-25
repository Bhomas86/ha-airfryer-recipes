# Entwicklungsplan – Airfryer Recipes

[Deutsch](ROADMAP.de.md) | [English](ROADMAP.md)

**Eigentümerwunsch (25.12.2026):** Unnötige Bereitstellungssperren bei der Turbo Tower entfernen: Normale Einzel- und kombinierte Einstellungen dürfen bei bereiten/ausgeschalteten oder auf den physischen Start wartenden Fächern übertragen werden. SYNC/MATCH darf eine vorbereitete Kombination ersetzen; Einzelübertragung verlangt weiterhin Normalmodus. Nach verzögerter Aktualisierung einen konsistenten Bericht bis 60 Sekunden Alter verwenden und Bestätigungen (120 Sekunden) an tatsächlichen Zustand/Werte statt periodische Berichtszähler binden. Reines Bereitstellen, Berechtigungen, Wertebereichsprüfung, Sperre bei aktiven/unbekannten/offline Fächern, Einmalbestätigung, keine Wiederholung/Nachholung und ausdrücklich frisch gelesene Bereitschaft zur Wiederfreigabe nach unklarem Ergebnis bleiben erhalten. Inbetriebnahme-Serien behalten die exakte Prüfung eigener vorbereiteter Werte. Eigentümer genehmigt am 25.12.2026 den Merge von PR #54 und die Veröffentlichung von 0.2.2. Geräteabnahme bleibt offen. [Release-Hinweise](releases/0.2.2.de.md).

**Issue #52 (08.12.2026, Ziel 0.2.1):** Eigentümer genehmigt GPT-6.2 und alle Controller-Releases ab den bisherigen funktionsbezogenen Mindestversionen ohne Obergrenze. Versionszulassung ist keine Geräteabnahme. Registrierte öffentliche Aktionsschemata und interne Transportschnittstelle vor dem Bereitstellen prüfen; bestehende Status-, Berechtigungs-, Bestätigungs-, Startschutz- und Einmalprüfungen erhalten. Fertigmeldungen weiter anhand gültiger Telemetrie prüfen. Irreführende Produktiv-Testmeldungen ersetzen; Controller-Version und Kompatibilitätsgrund anzeigen. Implementierung und vollständige automatisierte Prüfung abgeschlossen (300 Python-Tests je 3.12/3.14, 141 JavaScript-Tests, HACS und Hassfest bestanden). Eigentümer genehmigt am 08.12.2026 ausnahmsweise die Geräteabnahme nach Stable-Veröffentlichung; diese bleibt offen. [Release-Hinweise](releases/0.2.1.de.md).

**0.2.0 (2026-11-09):** Eigentümer verlangt produktive Oberfläche ohne Testwerkzeuge einschließlich Dashboard-Testmodus. Stable blendet Inbetriebnahme-/Vorschautasten aus und nutzt normales bestätigtes Bereitstellen auch für bisherige dry_run-Karten; Beta zeigt Werkzeuge/Standard-Testmodus wieder. Backend-Sicherheit/Testvorschau-APIs bleiben erhalten. [Änderungen und Update](releases/0.2.0.de.md).

**Stable-0.1.0-Releasebedingungen (2026-11-09):** Eigentümer erlaubt PR-#49-Merge, finale Actions, Release-PR-Merge und stabile Veröffentlichung nach grünen Prüfungen; verzichtet auf erneuten Handy-Dateinamentest. PR #49 zusammengeführt. Stabile Dokumentation/Versionsmetadaten konsolidiert; keine Steuer-/Speicheränderung. Vollständige Matrix-/HACS-/Hassfest-Ergebnisse werden vor Veröffentlichung am Release-PR/Release festgehalten. [Bedingungen und Freigabe](reports/RELEASE_0_1_0.de.md).

**b26-Abnahme / b27-Downloadkorrektur (2026-11-09):** Eigentümer bestätigt SYNC/MATCH, verworfene Bestätigung, keinen Heizstart, Diagnoseexport, Neustarterhalt und genau eine tatsächliche Fertigmeldung. PR #48 unter bedingter Freigabe zusammengeführt. Folgezweig ersetzt kryptische Blob-Dateinamen durch authentifizierten benannten HTTP-Anhang derselben Vorschau. Native Dateinamenprüfung offen; keine Sendeänderung. [Abnahme und Prüfungen](reports/B26_ACCEPTANCE_AND_DOWNLOAD.de.md).

**b26-Test-Beta-Veröffentlichung vorbereitet (2026-11-08):** Eigentümer beauftragt eine veröffentlichte Beta und erlaubt PR-#48-Freigabe nach erfolgreichen Tests. PR bis zu bestätigten nativen Ergebnissen offen halten. Umfasst Abnahme #1/#10, aktuelle Abschlussvalidierung und Vorbereitung von Stable 0.1.0. Kein neuer Code oder Actions. [Release und Testcheckliste](releases/0.1.0b26.de.md).

**Eigentümerentscheidung / b26 (2026-11-08):** Absicherung ohne Controller-Änderung in Airfryer Recipes umgesetzt. Eigener Einmal-Sender prüft beide Fächer nach Anmeldung an der HTTP-Übergabe, teilt Sperren/unklare Ergebnisse und unterstützt genaue Bestätigung samt serverseitigem Testmodus. Controller-Patch-Abhängigkeit entfernt. 285 Python-3.12- und 135 Frontend-Tests bestanden; native Abnahme offen. [Aktuelles Verhalten und Tests](reports/ISSUE_1_OWN_GUARD.de.md).

**Freigegebene Weiterentwicklung (2026-11-08):** PR #48 enthält jetzt Controller-Nachprüfung, explizite Anfragen-/strikte Antwortvorbereitung, konservative Berichtssperren und einen getesteten Controller-Patchvorschlag. Echte SYNC-/MATCH-Übertragung bleibt bis zur Controller-Korrektur aus. 266 Python-3.12- und 133 Frontend-Tests bestanden; 3.14 in dieser Laufzeit nicht verfügbar. [Aktueller Umfang](reports/ISSUE_1_CONTROLLER_103.de.md).

**Controller-Prüfung (2026-11-08):** Stabile 1.0.3 und beta 1.0.4-beta.1 bieten jetzt explizite Werte, Strikt-/Einmal-/Rücksetzoptionen und strukturierte SYNC-/MATCH-Ergebnisse. Der Busy-Rückkehrfehler ist behoben. Zwölf isolierte Fälle mit echten Funktionen/simulierter API reproduzieren weiterhin Senden bei fehlendem/unbekanntem Fach. Echte Übertragung für #1 bleibt gesperrt; frühere erfolgreiche Eigentümer-Aktionstests bleiben gültig. [Nachweise und gezielte Korrektur](reports/ISSUE_1_CONTROLLER_103.de.md).

**Issue #1 (2026-11-05):** PR #47 mit Eigentümerfreigabe zusammengeführt. b25-Entwicklung ergänzt getrennte, servergeprüfte SYNC-/MATCH-Vorschauen; keine kombinierten Geräteübertragungen. Geprüfte Controller-beta.3 und aktuelle beta.4 bieten weiterhin keine expliziten strikten Einmal-Werte und sichere Behandlung vorbereiteter Fächer. Echte Übertragung für #1 bleibt bis zu öffentlichem Controller-Vertrag und nativer Abnahme blockiert. [Nachweise und konkrete Anforderungen](reports/ISSUE_1_SYNC_MATCH.de.md).

**Issue #10 (2026-11-05):** b24-Entwicklung enthält Diagnosevorschau/-download mit Positivliste nur für Administratoren und optionale Companion-Fertigmeldungen. Standardmäßig aus, nur frische Meldungen gart→fertig; kein Nachholen oder Wiederholen. Native Abnahme steht aus. Actions für PR #46/b23 bestanden. [Umfang und Prüfungen](reports/ISSUE_10_SUPPORT.de.md).

**b23 (04.11.2026):** Eigentümer bestätigt gezielten b22-Speicher-/Neustarttest und wünscht Entfernung der Kommentare zu ungeprüften Grenzen/Senden. Programmauswahlen zeigen nur lokalisierte Namen; Hinweise auf fehlende Programme und Backend-Fähigkeitsdaten/-Prüfungen bleiben erhalten. Offizielle HACS-/Hassfest-Nachweise bleiben getrennt. [Änderung und Prüfungen](releases/0.1.0b23.de.md).

**b22-Abschlussprüfung (04.11.2026):** Eigentümer bestätigt abgeschlossene 44-Schritt-Rückmeldungsfolge, Karte und Gären-Rezeptablauf. Favoritenkapazität/gelöschte Verweise korrigiert und native Store-Dateien nach Schreiben geprüft. 232 Python-Tests je 3.12/3.14 plus 125 Frontend-Tests bestanden. Aktueller nativer Speicher-/Neustarttest und offizielle HACS-/Hassfest-Nachweise bleiben vor einem Kandidaten offen. [Prüfung und Umfang](reports/FINAL_REVIEW.de.md).

**b21 (04.11.2026):** Eigentümer bestätigt beide b20-Varianten; B wird zuerst/Standard ohne eigenes UI-Update. Controller 1.0.3-beta.3 geprüft/gepinnt, Modelltemperaturen und Gären mit ungeprüfter Herkunft übernommen und beaufsichtigten Lauf auf 44 Einstellungen beider Fächer erweitert. Native Grenzwert-/Gären-Abnahme offen. [Prüfung und Testtabelle](reports/ISSUE_7_CONTROLLER_BETA3.de.md).

**b20 (04.11.2026):** Eigentümer wünscht beide Gerätebild-Entwürfe als Karteneinstellung. A nutzt eine dünne aktive Kontur und kleine Markierungen; B nutzt unsichtbare, antippbare eingerichtete Bildbereiche mit sichtbarer Fachauswahl neben dem Foto. Bildeditor-Rechtecke bleiben zum Positionieren sichtbar. Umgesetzt; native Abnahme offen. [Einstellungen und Prüfungen](releases/0.1.0b20.de.md).

**b19 (03.11.2026):** Eigentümer bestätigt b18-Bildspeicherung nach Seitenneuladen. Nach erfolgreichem Speichern Karten derselben Seite aktualisieren, beim Wiedereinblenden nachladen und Speichern sichtbar bestätigen; Geräteberechtigungen und Garentwürfe erhalten. Neue native Aktualisierungsabnahme offen. [Korrektur und lokale Prüfungen](releases/0.1.0b19.de.md).

**b18 (03.11.2026):** b17-Karteneditor lokal bestätigt. Private Gerätebild-Galerie/Uploads und relative Fachbereiche pro Gerät mit Admin-Schreibrechten umgesetzt; native neue Abnahme offen. [Einrichtung und Grenzen](releases/0.1.0b18.de.md).

**b17 (03.11.2026):** Drei lokale b16-Freigabeprüfungen bestanden. Karteneditor um Darstellungsgrößen, unabhängige Grafikgröße und Status-/Historienanzeige ergänzt; Standardeinstellungen und Backend-Prüfungen unverändert. [Umsetzung und Prüfung](releases/0.1.0b17.de.md).

**b16-Ganzgerätefreigabe (02.11.2026):** Nach Card-/Historien-/Neustart-Grundabnahme adminverwaltete Benutzer-/Gerätefreigaben umsetzen, gemäß Eigentümerkorrektur: Alle Fächer und verfügbaren Programme gehören zur Gerätefreigabe. Begrenzte Erkennung/Historie/Testvorschau/beaufsichtigtes Senden und Entzugsprüfungen ergänzen; Rezept-/Sicherheitsverwaltung und Testfolgen bleiben adminpflichtig. 203 Python-/93 Frontend-Tests lokal bestanden; neue native Zwei-Konten-Abnahme offen. [Umsetzung und Ablauf](reports/ISSUE_8_DEVICE_ACCESS.de.md). Keine GitHub Actions.

**b15-Ressourcenregistrierung (02.11.2026):** Eigentümer bestätigt b14-Anzeige nach manueller Modulregistrierung. Dieselbe Dashboard-Ressource im Storage-Modus automatisch registrieren/aktualisieren, manuellen Eintrag/andere Ressourcen erhalten und YAML-Alternative beibehalten. Nur die aktuelle Beta veröffentlicht lassen; ältere als Entwürfe samt Tags/Code/Assets erhalten. 178 Python-/84 Frontend-Tests lokal bestanden; automatische native Abnahme offen. [Nachweis und Ablauf](reports/ISSUE_8_CARD_RESOURCES.de.md). Keine GitHub Actions.

**Card-Ladekorrektur 0.1.0b14 (02.11.2026):** Doppelte Registrierung bei bereits vorhandener Rezeptansicht reproduziert; Elementdefinition schützen und aktuelle Basisklasse direkt importieren. Vier vollständige ES-Modulladetests ergänzt; 170 Python-/84 Frontend-Tests lokal bestanden. Eigentümer bestätigt installierte b13; native Sichtbarkeit unter b14 noch offen. [Nachweis und Alternative](reports/ISSUE_8_CARD_LOADING.de.md). Keine GitHub Actions.

**Dashboard-Beta 0.1.0b13 (2026-11-02):** Freigegebenen neutralen Entwurf 1A mit getrennt dauerhaft gespeicherten zuletzt gesendeten Einstellungen je Fach, Rezept-/Manuell-Bedienung und grafischem Editor umgesetzt. Testvorschau voreingestellt; echte Übertragung verwendet die vorhandene beaufsichtigte Beta ausschließlich für Administratoren. Backend-Geräterechte für normale Benutzer, Personalisierung und native HA-/Companion-Abnahme bleiben offen. [Umsetzung und lokale Prüfung](reports/ISSUE_8_DASHBOARD_CARD.de.md). 170 Python-/80 Frontend-Tests lokal bestanden. Keine GitHub Actions.

**Rezeptabnahme 01.11.2026: R1/R2 als bestanden gemeldet.** Nach der Editor-Korrektur bestätigt der Eigentümer die gespeicherte Rezeptübertragung auf Fach 1 und 2. R3–R7 und restliche Editorvarianten bleiben separat offen. [Nachweis und nächste Prüfungen](reports/ISSUE_7_LOCAL_ACCEPTANCE.de.md). Dashboard samt Backend-Benutzerrechten bleibt das nächste Umsetzungspaket nach gezielter Abnahme. Nur Dokumentation; kein neuer Release und keine GitHub Actions.

**Lokale Abnahme 01.11.2026: Alle zwölf Schritte BESTANDEN.** Der Eigentümer bestätigt die vollständige geführte Folge mit sechs Programmen auf Fach 1 und 2 sowie das anschließend ausgeschaltete Gerät. [Exakte Werte und Nachweisgrenzen](reports/ISSUE_7_LOCAL_ACCEPTANCE.de.md). Nächster offener Gerätepunkt: modellabhängige Adaptergrenzen und Gären; anschließend gezielte Grenzwert-/Fehlerabnahme. Kein neues App-Update und keine GitHub Actions für diesen Dokumentationsnachtrag.

**Status (29.10.2026):** Alle 31 Anforderungen sind beschlossen. Rezeptspeicher, authentifizierte API und lokal abgenommene Admin-Verwaltung sind gemergt. PR #19 mit Geräte-Testvorschau und Programmauswahl ist seit 25.10.2026 gemergt; HACS-Vorabversion `0.1.0b2` wurde auf dem Handy erfolgreich abgenommen. PR #20 korrigiert die HACS-Versionsanzeige. Issue #7 bleibt für die sichere echte Übertragung offen: Beta-Vertrag und modellspezifische Fähigkeiten müssen lokal verifiziert werden. Danach folgt das Dashboard (#8). Siehe [Abnahmebericht](reports/ISSUE_7_DRY_RUN_UI.de.md) und [Architektur](ARCHITECTURE.de.md).

**Prüfung vom 30.10.2026:** Der unveränderte Beta-Vertrag reicht weiterhin nicht zur Live-Freigabe. Modellspezifische Nachweise und frische Gerätebestätigung fehlen; siehe [erneute Vertragsprüfung](reports/ISSUE_7_BETA_REVIEW.de.md).

**Nächstes Testpaket 0.1.0b3:** Separater beaufsichtigter Schnittstellentest vor der Geräteabnahme, vom Eigentümer beauftragt. Keine normale Gerätesteuerung oder Kompatibilitätsfreigabe. [Umsetzung und lokale Tests](reports/ISSUE_7_BETA_SEND.de.md).

**Beta-Korrektur 0.1.0b4:** Der erste lokale Versuch wurde vor dem Senden durch die Aktualitätssperre blockiert. Die Vorbereitung fordert jetzt einmal eine neue lesende Statusabfrage an. Echte Übertragung weiterhin nicht abgenommen. [Prüfbericht und Wiederholung](reports/ISSUE_7_STATUS_REFRESH.de.md).

**Lokale Abnahme 30.10.2026: Beide Fächer BESTANDEN** für Airfry 170 °C, eine Minute, ohne Heizstart und ohne Änderung des jeweils anderen Fachs. Nächstes Paket ist die begrenzte Rezept-/manuelle Übertragung im Admin-Panel. [Abnahme und Grenzen](reports/ISSUE_7_LOCAL_ACCEPTANCE.de.md). Weitere Updates vorerst ohne GitHub Actions.

## Prioritäten und Abhängigkeiten

| Phase | Issue | Ergebnis | Voraussetzung | Prüfung |
| --- | --- | --- | --- | --- |
| 0 · Grundlage | [PR #2](https://github.com/Bhomas86/ha-airfryer-recipes/pull/2) | Rezeptmodell, JSON, Tests, 31 zweisprachige Anforderungen, Architektur, Codex-Regeln | Freigabe durch Nutzer | Python 3.12/3.14-CI, Code Review |
| 1 · Home Assistant | [#3](https://github.com/Bhomas86/ha-airfryer-recipes/issues/3) | Installierbare Integration, Einrichtung, Übersetzung, HACS-Metadaten | PR #2 | HA startet auch ohne Geräteadapter |
| 2 · Datenspeicherung | [#4](https://github.com/Bhomas86/ha-airfryer-recipes/issues/4) | Versionierter Speicher, CRUD, Migration, JSON-Import/-Export | #3 | Neustart, Migration, ungültige Daten |
| 3 · Berechtigte API | [#5](https://github.com/Bhomas86/ha-airfryer-recipes/issues/5) | Rechtegeprüfte WebSocket-Befehle | #3, #4 | Admin/Benutzer und manipulierte Requests |
| 4 · Rezeptverwaltung | [#6](https://github.com/Bhomas86/ha-airfryer-recipes/issues/6) | Responsive Admin-Seite, Deutsch und Englisch | #4, #5 | Bearbeitung ohne Airfryer, Rechte |
| 5 · Sichere Anbindung | [#7](https://github.com/Bhomas86/ha-airfryer-recipes/issues/7) | Airfryer-Control-Adapter, verifizierte Geräteliste mit Programmfunktionen, Befehlskoordinator, Testmodus | #3, #5 | Simulierte Sicherheitstests, lokale Cosori-Checkliste |
| 6 · Dashboard | [#8](https://github.com/Bhomas86/ha-airfryer-recipes/issues/8) | Interaktive Fächer, Rezept/Manuell, gerätespezifische Programmauswahl, Rückmeldungen und Karteneditor | #4, #5, #7 | Smartphone/Tablet, beide Fächer und Programmfunktionen, Offline |
| 7 · Individualisierung | [#9](https://github.com/Bhomas86/ha-airfryer-recipes/issues/9) | Bildergalerie, sichere Uploads, verschiebbare Fachpositionen | #8 | Skalierung, Rechte und Bildvalidierung |
| 8 · Beta-Freigabe | [#10](https://github.com/Bhomas86/ha-airfryer-recipes/issues/10) | HACS-Beta, zweisprachige Release Notes, Diagnose, optionale Fertigmeldung | #3–#8, ggf. #9 | CI, echtes HA und Gerätetests |
| Später | [#1](https://github.com/Bhomas86/ha-airfryer-recipes/issues/1) | SYNC/MATCH in Dashboard unter Verwendung vorhandener Aktionen | #7, #8 | Sicherheit und echte Gerätebestätigung |

**Vorgemerkter Folgepunkt zu #6:** Eine Kategorie über alle betroffenen Rezepte hinweg umbenennen oder mit einer anderen zusammenführen, etwa „Backen“ zu „Aufbacken“. Vor der Umsetzung sind Vorschau, Rechteprüfung, sichere Speicherung und Rückfallverhalten festzulegen. Die aktuelle Auswahlliste ändert bestehende Kategorien nicht automatisch.

**Programmwahl nach #7:** Die Administrator-Testvorschau liest die Programmauswahl aus dem öffentlichen Fähigkeitsdienst von Airfryer Control und kennzeichnet bestätigte, geschätzte und nicht gemeldete Werte sichtbar. Die spätere Eingabehilfe im Rezepteditor und die Sendebedienung verwenden ausschließlich verifizierte Gerätedaten und prüfen sie erneut im Backend. Ein Rezept speichert weiterhin keine feste Gerätebindung.

## Arbeitsteilung

- **ChatGPT kann übernehmen:** Architektur, Rezeptdatenmodelle, Python-Hilfsfunktionen, Tests, Dokumentation, Reviews sowie kleinere abgegrenzte Branches und Pull Requests.
- **Codex übernimmt geeignete größere Pakete:** HA-Lifecycle, Admin-Seite, Adapter und Dashboard. Vor jedem Paket gilt die [Modellrichtlinie aus AGENTS.md](../AGENTS.de.md): **ausschließlich GPT-6.1 Sol**, mit dem Denkaufwand **niedrig, mittel oder hoch**. Niedrig für einfache Aufgaben, mittel für normale Entwicklung und hoch für komplexe Architektur oder Sicherheitsaufgaben. Diese Regel gilt ab 29.10.2026 und ersetzt ältere Modellempfehlungen in Issues und Berichten.
- **GitHub Actions:** Begrenztes Kontingent: lokal gezielt prüfen, automatische PR-Prüfungen klein und pfadabhängig halten. Vollständige Python-Matrix und umfassende HACS-/Hassfest-Abnahme am Ende größerer Abschnitte bzw. vor Releases planen. Keine Code-CI für reine Dokumentation, keine zusätzlichen automatischen Merge-Läufe. Ausschließlich Simulationen, kein Zugriff auf echte Geräte oder Zugangsdaten.
- **Nutzer / lokales Home Assistant:** Installation, Neustart und reale Tests mit der Cosori anhand der [Testcheckliste](LOCAL_TEST_CHECKLIST.de.md).
- **Pull Requests:** Eigene Branches, vollständige deutsche und englische Dokumentation, Tests und Review vor dem Merge. Keine automatische Zusammenführung.

## Erste nutzbare Entwicklungsziele

**Meilenstein A – Rezeptverwaltung ohne Airfryer** nach #3–#6: Rezepte anlegen, ändern, importieren/exportieren und dauerhaft speichern, inklusive Admin-Berechtigungen.

**Meilenstein B – Sichere Übertragung ans Gerät** nach #7–#8: Cosori-Fach antippen, Rezept oder manuelle Werte einstellen und bewusst senden, ohne Fernstart der Heizung. Verbindung und Fehler sind erkennbar.

**Meilenstein C – HACS-Beta für Tester** nach #9/#10 nach Bedarf: Individualisierung, Prüfungen, Anleitungen, optionale verlässliche Fertigmeldungen, Diagnose und Veröffentlichung.

Keine konkreten Veröffentlichungstermine, bevor Installation und Sicherheitsprüfung am realen System durchgeführt wurden.

## Freigabekriterien

- Erfolgreiche CI- und Home-Assistant-Setup-Tests
- Keine blockierenden Dateizugriffe im Event-Loop
- Kein unbeabsichtigter Heizstart, Offline-Nachholen, Auto-Retry oder echte Befehle im Testmodus
- Admin-/Benutzerrechte werden vom Backend geprüft
- Sicherungen vor Migrationen und geschützter Import mit Konfliktvorschau
- **Vollständige deutsche und englische** Oberfläche, Issues, PRs, Dokumentation, Testberichte und Release Notes; Berichte zuerst auf Deutsch
- Reale Cosori-Tests nur mit den Angaben BESTANDEN / FEHLGESCHLAGEN / NICHT GETESTET dokumentieren

Beta 0.1.0b5: Auf Eigentümerwunsch beaufsichtigte Rezept-/manuelle Übertragung aller sechs aktuell gemeldeten, im geprüften Vertrag enthaltenen Programme. Keine allgemeine Modellfreigabe. [Umsetzung und Grenzen](reports/ISSUE_7_RECIPE_SEND.de.md), [60-teilige Abnahme](reports/BETA_0_1_0B5_TEST_PLAN.de.md). Ausschließlich lokal geprüft; keine GitHub Actions.

Eigentümerentscheidung: Einmalige Bestätigung der vollständigen beaufsichtigten Testliste, danach einzeln sequenzielle Schritte mit frischer Zustandsprüfung und Abbruch. Beta 0.1.0b6 enthält maximal zwölf normale Testeinstellungen auf beiden Fächern, keine automatische Garfolge. [Umsetzung und Abnahme](reports/ISSUE_7_GUIDED_BATCH.de.md). Keine GitHub Actions.

Eigentümervorgabe: Nach beaufsichtigtem Abbruch muss ein neuer Test ohne HA-Neustart möglich sein. Beta 0.1.0b7 erlaubt manuelle Wiederfreigabe erst nach frischem Bereitschaftsnachweis und verwirft alte Tokens; kein Replay. [Umsetzung und offener Abbruchgrund](reports/ISSUE_7_MANUAL_RECOVERY.de.md). Keine GitHub Actions.

Beta 0.1.0b8: Vom Eigentümer benannte Fach-Schalter zum gezielten Beenden eigener vorbereiteter Einstellungen vor Programmwechsel integrieren. Je Fach frische Kontrolle, nur turn_off, kein globales Beenden. [Verhalten und Abnahme](reports/ISSUE_7_ZONE_RESET.de.md). Keine GitHub Actions.

Beta 0.1.0b9: Beide Einzeltest-Buttons übernehmen dieselbe Formularauswahl; Bestätigung/Fehler werden ins Bild gescrollt. Dörren auf 35–95 °C begrenzen (Eigentümerangabe); Testfolge 55 °C / 360 Minuten nach erfolgreichem Einzeltest beider Fächer. Keine Mindestdauer daraus ableiten. [Korrektur und Abnahme](reports/ISSUE_7_SELECTED_TEST_SETTINGS.de.md). Keine GitHub Actions.

Beta 0.1.0b10: Sieben vom Eigentümer gemeldete Turbo-Tower-Temperaturbereiche getrennt von Adapterfähigkeiten hinterlegen und anzeigen. Beaufsichtigtes Senden erzwingt zusätzlich Modellgrenzen, behält aber die geprüften Adaptergrenzen bei; vollständige Bereiche und Gären benötigen eine Upstream-Anpassung. [Profil und Schnittmenge](reports/ISSUE_7_MODEL_TEMPERATURES.de.md). Keine GitHub Actions.

Beta 0.1.0b11: Rezept-/manuelle Bestätigungen an die WebSocket-Verbindung binden; Verwerfen vor Steuerübergabe serverseitig unterstützen, verspätete UI-Antworten und Offline-Anfragen sperren. Zwölf Rezeptübertragungen durch Routen/Repository/Sender simuliert, Daten unverändert. [Umsetzung und sieben gezielte Gerätefälle](reports/ISSUE_7_RECIPE_LIFECYCLE.de.md). Reale neue Abnahme offen; danach Dashboard samt Backend-Benutzerrechten. Gären/erweiterte Temperaturen zurückgestellt. Keine GitHub Actions.

Beta 0.1.0b12: Rezepteditor mit gemeldeten Programmen des gewählten Airfryers als Auswahlliste; exakte Kennungen speichern, alte Kennungen nur nach ausdrücklicher Auswahl und Speichern korrigieren. Freie Eingabe/fehlender Adapter bleiben unterstützt, Entwürfe bei Render-Vorgängen erhalten. [Umsetzung und erneute Rezeptabnahme](reports/ISSUE_7_EDITOR_PROGRAM_PICKER.de.md). Keine Sendefreigabe oder neuen Programme daraus ableiten. Keine GitHub Actions.

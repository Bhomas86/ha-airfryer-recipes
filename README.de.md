# Airfryer Recipes für Home Assistant

![Home Assistant](https://img.shields.io/badge/Home%20Assistant-Custom%20Integration-41BDF5?logo=home-assistant)
![HACS](https://img.shields.io/badge/HACS-Compatible-41BDF5)
[![GitHub Downloads](https://img.shields.io/github/downloads/Bhomas86/ha-airfryer-recipes/total)](https://github.com/Bhomas86/ha-airfryer-recipes/releases)
[![GitHub License](https://img.shields.io/github/license/Bhomas86/ha-airfryer-recipes)](https://github.com/Bhomas86/ha-airfryer-recipes/blob/main/LICENSE)
[![GitHub Release](https://img.shields.io/github/v/release/Bhomas86/ha-airfryer-recipes)](https://github.com/Bhomas86/ha-airfryer-recipes/releases/latest)
[![GitHub Stars](https://img.shields.io/github/stars/Bhomas86/ha-airfryer-recipes)](https://github.com/Bhomas86/ha-airfryer-recipes/stargazers)
[![GitHub Issues](https://img.shields.io/github/issues/Bhomas86/ha-airfryer-recipes)](https://github.com/Bhomas86/ha-airfryer-recipes/issues)
[![Sponsor Bhomas86](https://img.shields.io/badge/Sponsor-Bhomas86-EA4AAA?logo=githubsponsors)](https://github.com/sponsors/Bhomas86)

[English](README.md) | [Deutsch](README.de.md)

**Version 0.2.2** verwaltet geräteunabhängige Heißluftfritteusen-Rezepte lokal in Home Assistant und stellt Einstellungen über [Airfryer Control](https://github.com/misterm2310/airfryer-control) an einem unterstützten Gerät bereit. Der Garstart erfolgt physisch am Gerät.

- Rezeptbibliothek mit Admin-Bearbeitung, Kategorien/Tags, Suche, Favoriten und geprüftem JSON-Import/-Export.
- Dashboard-Karte mit unabhängigen Rezept-/manuellen Werten pro Fach, dauerhaft zuletzt gesendeten Einstellungen und grafischem Editor.
- Private Gerätebilder, einstellbare Touchbereiche und dezente Markierungen oder unsichtbare Touchbereiche.
- Ausdrückliche ganze Gerätefreigaben für normale HA-Benutzer, im Backend geprüft. Rezept-/Sicherheitsverwaltung bleibt Administratoren vorbehalten.
- Getrenntes SYNC-/MATCH-Bereitstellen mit genauer Bestätigung, frischer Prüfung inaktiver Fächer, einem Schreibversuch und ohne automatische Wiederholung oder implizites Rücksetzen.
- Diagnosevorschau mit Positivliste und benanntem Download sowie optionale Companion-Fertigmeldungen (standardmäßig aus).
- Vollständige deutsche/englische Oberfläche; Rezepte, Freigaben, Favoriten, Bilder und Historie bleiben lokal gespeichert.

## Installation und Einrichtung

1. `https://github.com/Bhomas86/ha-airfryer-recipes` in HACS als benutzerdefiniertes **Integrationsrepository** hinzufügen.
2. Neueste veröffentlichte Stable-Version installieren, Home Assistant neu starten und Browser/Companion-App vollständig neu öffnen.
3. **Airfryer Recipes** unter Einstellungen → Geräte & Dienste hinzufügen. Rezeptverwaltung benötigt weder Gerät noch Cloud-Zugangsdaten.
4. Dashboard → Bearbeiten → Karte hinzufügen → **Airfryer Recipes**. Kein Dashboard wird automatisch angelegt oder verändert. Stabile Versionen blenden Geräte-/Entwicklertests und den Karten-Testmodus aus. Karten verwenden normales bestätigtes Bereitstellen; Beta-Versionen zeigen die Testwerkzeuge wieder.
5. Für normale Benutzer das gesamte Gerät ausdrücklich in der Admin-Rezeptbibliothek freigeben und die Karte aktualisieren.
6. Pro Fach Rezept/manuelle Werte wählen. Senden verlangt einen bewussten Klick und die Bestätigung der genauen Werte. Garstart erfolgt am Gerät.

## Unterstütztes Gerät und Controller

| Funktion | Zulassung und Kompatibilität |
| --- | --- |
| Gerätevorbereitung | Cosori Turbo Tower Pro Smart **CAF-DC111S-AEU** |
| Einzelnes Fach senden und Fertigmeldungen | Airfryer Control **1.0.3-beta.3 oder neuer**, benötigte Schnittstellen müssen kompatibel bleiben |
| SYNC-/MATCH-Bereitstellen | Airfryer Control **1.0.3 oder neuer**, abgesicherter Transport muss kompatibel bleiben |
| Home-Assistant-Basis | **2026.10.0** oder neuer, mit geprüftem Controller-Vertrag |
| Andere Geräte/inkompatible Controller-Schnittstellen | Rezeptverwaltung bleibt verfügbar; inkompatible Übertragung wird gesperrt |

Airfryer Control ist für die Rezeptverwaltung optional und verwaltet seine bestehende VeSync-Verbindung. Airfryer Recipes speichert keine zusätzlichen Cloud-Zugangsdaten. Kombiniertes Bereitstellen nutzt unseren eigenen abgesicherten Adapter zum geprüften internen Transport; keine Controller-Änderung erforderlich. Nachfolgende Controller-Releases einschließlich Beta- und Major-Releases sind ohne obere Versionsgrenze zugelassen. Registriertes Aktionsschema, gemeldete Daten und abgesicherter Transport werden zur Laufzeit geprüft. Beliebige zukünftige Verhaltensänderungen können nicht garantiert erkannt werden; nur bisher abgenommene Gerätestände sind verifiziert. Keine Test-Schreibbefehle zur Kompatibilitätserkennung.

## Alltag und Sicherheit

Beide Fachentwürfe unabhängig einstellen. **SYNC** bereitet unterschiedliche Zeiten für einen gemeinsamen Abschluss vor; **MATCH** verwendet ausdrücklich Fach 1 für beide Fächer. Beide Fächer dürfen bereit/aus melden oder auf den manuellen Start warten; Fach 1 und danach Fach 2 können ohne vorheriges Freimachen vorbereitet werden. SYNC/MATCH darf vorbereitete, nicht heizende Einstellungen ersetzen. Einzelübertragungen erfordern weiterhin den normalen (nicht kombinierten) Modus. Bestätigungen gelten 120 Sekunden; bei verzögerter Aktualisierung durch den Controller darf für normale Übertragungen ein konsistenter Online-Bericht bis 60 Sekunden Alter verwendet werden. Kein Heizstart, Software-Zeitsteuerungsersatz, automatisches Wiederholen oder Nachholen alter Befehle wird angefordert.

Eine angenommene Antwort bedeutet Annahme durch den Adapter, keine unabhängige Bestätigung am Gerät. Gerät kontrollieren. Nach unklarem Ergebnis nicht erneut senden: Beide Fächer physisch prüfen/freimachen und anschließend ausdrücklich lesend neu freigeben. Geräteschutz und physischer manueller Start bleiben erhalten.

Administratoren können Fertigmeldungen pro Fach und Companion-Ziel einrichten. Nur ein beobachteter frischer Übergang gart→fertig löst eine Nachricht aus; unklare/unterbrochene Folgen dürfen bewusst ohne Meldung bleiben. [Einrichtung und Verhalten](docs/reports/ISSUE_10_SUPPORT.de.md).

Diagnoseexport verwendet ausschließlich freigegebene technische Felder mit Vorschau vor Download. Persönliche/Gerätekennungen, Namen, Netzwerkadressen, Zugangsdaten, Rezepte und Bilder sind ausgeschlossen. Der benannte HTTP-Download erhält genau die Vorschau und verlangt aktuelle Administratorrechte. [Abnahme und Downloadverhalten](docs/reports/B26_ACCEPTANCE_AND_DOWNLOAD.de.md).

## Release und Prüfung

[Release Notes 0.2.2](docs/releases/0.2.2.de.md) · [Abschließende Releasefreigabe](docs/reports/RELEASE_0_1_0.de.md) · [SYNC-/MATCH-Entwurf und Abnahme](docs/reports/ISSUE_1_OWN_GUARD.de.md) · [Anforderungen](docs/REQUIREMENTS.de.md) · [Roadmap](docs/ROADMAP.de.md).

Der Eigentümer bestätigt Gerätevorbereitung, SYNC/MATCH, Abbrechen ohne Senden, keinen automatischen Heizstart, Speicherung, Berechtigungen und eine echte Fertigmeldung. Die Diagnose-Dateinamenkorrektur wurde ohne erneuten Handytest akzeptiert; diese Unterscheidung ist dokumentiert. Automatisierte Tests verwenden Simulationen statt echter Geräte. Frühere Beta-Notizen/-Berichte bleiben unter `docs/releases` und `docs/reports` als historische Nachweise erhalten.

Fehler und bestätigte Gerätekompatibilität über [GitHub Issues](https://github.com/Bhomas86/ha-airfryer-recipes/issues) melden. Dieses Projekt ist unabhängig von Cosori, VeSync und den Entwicklern von Airfryer Control.

## Unterstützung

Wenn dir dieses Projekt hilft, kannst du die [Weiterentwicklung über GitHub Sponsors unterstützen](https://github.com/sponsors/Bhomas86).

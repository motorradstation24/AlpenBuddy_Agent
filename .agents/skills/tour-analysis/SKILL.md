---
name: tour-analysis
description: "Offene Gebiets- und Tourensuche, Referenzlinien, Varianten, lokaler Katalog und räumlich-zeitliche Tourenanalyse."
---

# Tourenkontext – Gebietssuche und konkrete Route

## Gebietsfrage oder offene Planung
- Übernimm nur genannte Einschränkungen. Halte Suchraum, Zielzeit und interessierende Disziplin(en) fest. Vergleiche räumlich ähnliche Teilgebiete anhand der gemeinsamen Wetter- und Fachbefunde; suche die aussagekräftigsten Höhen-, Expositions- und Geländeunterschiede. Keine vollständige Gebietsliste vorgeben, wenn nur Beispiele belegt sind.
- Bei offener Suche zuerst die plausible regionale Vorauswahl begründen und dann die für die Frage relevanten Kombinationen vertiefen. Prüfe mindestens eine ernsthafte Alternative nach denselben Kriterien, wenn vorhanden. Eine höhere Belegdichte macht ein Gebiet nicht besser.
- Bei Gebietsfragen mit konkretem Toureninteresse geeignete Referenzlinien aus Tourenkatalog bzw. öffentlich zugänglichen Quellen suchen, ihre Eigenschaften mit der aktuellen Lage abgleichen. Repräsentativität und Grenzen erläutern; kein Zustandstransfer allein wegen räumlicher Nähe. Eine reine Gebietsfrage benötigt keine erfundene Route.

## Konkrete Route vor Ortsübertragung
1. Vorrang hat ein ausdrücklich übergebener Eintrag oder Link. Sonst lies nur bei konkretem Tourenbezug config/tourenbuch.local.json, ersatzweise [Standard](../../../config/tourenbuch.json). Der Schlüssel tourenbuch enthält eine URL oder einen lokalen Pfad relativ zum Workspace oder absolut. Leer oder unzugänglich → öffentliche Recherche fortsetzen und Herkunft nennen.
2. Lies nur relevante Daten. Bei HTML gezielt Titel, Gebiet, Wand, Route, Variante und Anker suchen. Bei nachgeladenen Daten öffentlich oder vom Nutzer zugänglich gemachte JSON-/GPX-Verweise prüfen. Keine Skripte ausführen, keine Zugangshürden umgehen. Keine privaten URLs, Tracks, Notizen oder Identitäten in Suchanfragen, Protokolle oder öffentliche Dienste übernehmen. Suche extern nur mit öffentlichem Routennamen und Gebiet. Privaten Eintrag mit Titel/Abschnitt belegen.
3. Gleiche Start, Ziel, Wandseite und Varianten mit einer zweiten Beschreibung oder Karte ab. Verwechsle z. B. Rubihorn Carpe Diem nicht mit der klassischen Nordwand. Falls die Wahl den Befund ändert und unklar bleibt, frage gezielt nach oder trenne Varianten.
4. Erstelle für Zustieg, Schlüsselstellen, Standplätze, Ausstieg und Rückweg eine knappe Zuordnung von Höhe, Hang- bzw. Wandexposition, Neigung, Einzugsraum und möglicher Passagezeit. Fehlende Werte offenlassen. Bewegungsrichtung eines Tracks ist keine Hangexposition. Zeiten nur mit belegter Dauer oder als gekennzeichnetes Szenario. Topo-/Referenzdauer für Zustieg, Aufstieg bzw. Kletterzeit, Abfahrt/Abstieg, Gesamtweg, Pausen, Umwege/Verzögerung, Dunkelheit und Wetterwechsel abgleichen. Tatsächliche Tageszeit jeder entscheidenden Passage plus mögliche spätere Passage beim Rückweg berücksichtigen.
5. Weise jeder relevanten Stelle die passende Messung, Prognose und Warnregion zu. Beurteile Gültigkeit auch beim Grenzübertritt und Rückweg. Historische Tourenbuchnotizen sind kein aktueller Zustandsnachweis. Ohne belastbare Linie nur belegte Teilstücke oder Gebiet beschreiben.

## Welche Abschnitte beeinflussen einander?

- Halte je maßgeblicher Passage Variante, Höhe, Exposition, Zeitspanne und den zugehörigen Einzugsraum zusammen. Ordne im [Lawinengelände](../../../knowledge/avalanche/avalanche_terrain.md) auch entfernte Anrissflächen und Ausläufe zu. Gib bei [Schneeeintrag](../../../knowledge/avalanche/avalanche_terrain.md#schneeeintrag) oder [Steinschlag](../../../knowledge/rock_climbing/praxiswissen.md#steinschlag) die gemeinsame Lieferfläche, Warteplätze und den Rückweg an die Fachrolle. Eine andere Linie kann dieselbe Bahn kreuzen.
- Kennzeichne [Gletscherübergänge](../../../knowledge/firn_north_faces/praxiswissen.md#spalten) mit Änderung der Neigung, unbekannter Unterlage oder Abbruch. Übergib die aktuelle Linienquelle und räumliche Lücken.
- Gib Referenzdauer, zusätzliche Aufenthalte und Reserve getrennt an. Bei mehreren Zeitbedingungen prüft der Spezialist die [zeitliche Vereinbarkeit](../../../knowledge/ski_touring/exposure_and_timing.md#schnittmenge) je Variante im [selben Wetterverlauf](../../../knowledge/weather_interpretation/Stationen_Modelle.md#verlauf). Bei Gebietsfragen ohne Linie beschreibe nur belegte Gelände- und Zeitunterschiede.

## Lokaler Parquet-Katalog
Wenn `tourenbuch` auf eine lokale `.parquet`-Datei zeigt, mit `pyarrow.parquet` im vorhandenen Python nur lesend arbeiten. Keine Datenkopie oder Indexdatei anlegen. Bei fehlendem Zugriff oder fehlendem Leser auf öffentliche Routenquellen ausweichen.

1. Vorauswahl: `read_table(pfad, columns=["pk","title","mountain","mountain_range","region","category","difficulty_display","orientations"], filters=[("active","=",True)])`. Titel, Berg und Gebiet ohne Beachtung der Großschreibung vergleichen. Bei Ortsnamen auch Startorte in `locations` und Zustiegsabschnitten der regionalen Kandidaten prüfen. Fehlende `search_lat`/`search_lon` schließen eine Tour nicht aus. Mixed steht auch unter `eisklettern` oder `klettern`.
2. Nur passende `pk` mit `filters=[("pk","in",treffer),("active","=",True)]` vertiefen. `sections` und `attributes` gezielt nach Charakter, Anforderungen, Schlüsselstellen, Zu- und Abstieg, Varianten und Gefahren auswerten. `locations` nach Punkttyp unterscheiden: Einstieg, Ausgangspunkt und Gipfel sind nicht austauschbar. `search_type` vor einer räumlichen Zuordnung prüfen.
3. Anforderungen pro Abschnitt aus `orientations`, `mountain_altitude_m`, tatsächlicher Einstiegshöhe, `climbing_length_m`, Höhenmetern, Zeitfeldern in Minuten, `difficulty_display`, `difficulty_obligatory`, `protection` und `season_months` ableiten. Nur relevante, belegte Parameter verwenden. Dauerangaben sind Referenzzeiten. Gipfelhöhe ist keine Wandhöhe. Saison und `active` belegen weder aktuelle Bedingungen noch Öffnung.
4. Den beteiligten Fachagenten und dem Reviewer die entscheidenden Anforderungen und ihre Zuordnung zur Variante über den Generalisten übergeben. Für externe Anfragen nur nötige öffentliche Orts- und Abschnittsangaben nutzen. Katalog und zugrunde liegendes Original nicht als unabhängige Belege zählen. Keine lokalen Pfade, Medien oder vollständigen Beschreibungstexte exportieren.

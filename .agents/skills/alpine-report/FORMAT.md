# Lokaler PDF-Export
Ab Projektwurzel mit dem vorhandenen Python-Interpreter ausführen. Pfade durch die tatsächlichen lokalen Pfade ersetzen.

    python .agents/skills/alpine-report/scripts/render.py eingabe.json reports/AlpenBuddy_Test_2026-01-02.pdf

Python ab 3.9 und ReportLab. UTF-8-JSON, Klartext ohne Markdown. Die integrierte Schrift unterstützt westeuropäische Zeichen. Bei nicht unterstützten Zeichen im Originaltitel nach Möglichkeit einen lokalen Unicode-fähigen Druckweg nutzen. Keine Dateien überschreiben.

## Gemeinsamer Lauf

Nur für die Verhältnisanalyse nach AGENTS.md. Pro Anfrage einen freien, Git-ignorierten Ordner unter `_temp/laeufe/` anlegen. Nur öffentliche, erforderliche Belege und bereinigte Frage speichern. Keine privaten Tracks, Namen, Tokens oder internen Überlegungen. Gleiches Format bei einer Tour und beim Gebietsvergleich. Kein zusätzliches Dossier erzeugen.

**Generalist.** Lege in `lauf.json` die Teilfragen und das erwartete Grafik-Soll an. Die Fachrollen lesen im selben Ordner. Nur der Generalist aktualisiert die gemeinsame Datei.

1. Vor dem Fachurteil den kurzen, druckfertigen Wetterbefund eintragen. `lage` verbindet Vorgeschichte, Strömung und regionale Unterschiede. `phasen` enthält chronologisch die relevanten Tagesabschnitte oder zusammengehörigen Tage, bei einer Messfrage genügt ein Zeitraum. Quellen direkt zuordnen. Fehlende Zeitauflösung offenlassen. Belegdateien für die entscheidenden Mess- und Prognosereihen jetzt bereitstellen.
2. `python .agents/skills/alpine-report/scripts/render.py --wetter _temp/laeufe/ID` prüft Wettertext, Quellen und geplante Reihen unabhängig von noch ausstehenden Karten und Fachantworten. Die ausgegebene Kennung zusammen mit Befund und Reihen an die beteiligten Fachrollen geben. Die Rollen melden ihre konkrete Ableitung mit dieser Kennung zurück. Bei direkter Wetterfrage übernimmt dies die Meteorologie.
3. Die geprüfte gemeinsame Folge in `wirkung.text` eintragen, die zurückgemeldete Kennung in `wirkung.stand`. Eine Änderung von Wetter oder Reihen erfordert erneuten Abgleich mit den betroffenen Rollen und bei geänderter Aussage erneute Gegenprüfung. Die Kennung belegt den Datenstand, die inhaltliche Verwendung prüft der Generalist.

Synthetisches Beispiel zum Abschluss. Den Platzhalter durch die Kennung aus Schritt 2 ersetzen.

```json
{
  "area":"Testgebiet", "target":"01.01.2026", "as_of":"01.01.2026 10:00 MEZ",
  "question":"Wie war die Frostphase im Testgebiet?",
  "antworten":{"Frost im Tal":"M1 belegt Frost an der Station, Wandtemperatur offen."},
  "wetter":{
    "lage":"Im Testtal stieg die Lufttemperatur am Morgen an [M1].",
    "phasen":{"01.01., 06 bis 08 Uhr":"Von -4 auf -2 °C auf 1000 m. Um 07 Uhr fehlt die Messung [M1]."},
    "quellen":[{"text":"[M1] Teststation, 01.01.2026 06–08 MEZ","url":"https://example.org/"}]
  },
  "wirkung":{"stand":"KENNUNG","text":"Wie lange der Frost anhielt, bleibt wegen der Messlücke offen."},
  "summary":"Frost an der Talstation. Die Dauer ist wegen der Messlücke unsicher.",
  "soll":{"M1":"series","K":"station_map","B":"synoptic_map"},
  "offen":{"K":"Testtal, 1000 m. Im Test fehlt eine freigegebene Karte.",
           "B":"Für die lokale Messfrage ist keine Bodenanalyse erforderlich."}
}
```

**Fachrollen.** Für jede übergebene Grafik aus den Quelldaten per Code eine Datei `<ID>.beleg.json` erstellen. `block` entspricht dem bestehenden V2-Format unten. Die ID ist im Lauf eindeutig. Metadaten nach alpine-research neben dem Block unter `meta` belassen. Nur der Block und die Quellen werden gedruckt. Beispiel für `M1.beleg.json`:

```json
{
  "kapitel":"history",
  "quellen":[{"text":"[M1] Teststation, 01.01.2026 06–08 MEZ","url":"https://example.org/"}],
  "meta":{"verfahren":"Testwerte im Stundenraster, 2 von 3 belegt"},
  "block":{"title":"Lufttemperatur","unit":"°C","context":"Testtal 1000 m, 01.01.2026 MEZ",
    "series":[{"station_id":"tal","name":"Tal","kind":"Messung","step_min":60,
      "data":[["2026-01-01T06:00+01:00",-4],["2026-01-01T07:00+01:00",null],["2026-01-01T08:00+01:00",-2]]}],
    "caption":"Beide Messungen unter Null, 07 Uhr fehlt [M1]."}
}
```

- `soll` enthält passend zur Frage `series`, `intervals`, `sectors` und je einmal `station_map` und `synoptic_map`. Nur tatsächlich fehlende oder fachlich entbehrliche Grafiken in `offen` mit kurzer druckbarer Begründung und Folge. Bei fehlender Stationskarte Ortsübersicht ergänzen. Belegdateien ohne Soll-Eintrag oder trotz Ausfallmeldung lösen Fehler aus. Bei relevanten Reihen Zeitverlauf sichern, keine künstliche Mindestzahl von Stationen.
- Zielkapitel `weather`, `history`, `activity` oder `hazards`. Stationskarte nach `map`, Bodenanalyse nach `weather`. Karten brauchen zusätzlich `lizenz` auf Dateiebene, Bilddatei im selben Ordner (nur Dateiname) und sichtbare Attribution im Block. Für Prognosen den Lauf oder dessen Fehlen angeben.
- **Nach dem Audit, vor Chatantwort oder direktem Export** `python .agents/skills/alpine-report/scripts/render.py --freeze _temp/laeufe/ID` ausführen. ID durch den konkreten Ordner ersetzen. Der Trockenlauf prüft Belege und hinterlegt Prüfsummen in `stand.json`. Er erstellt kein PDF. Bei Änderungen nach dem Abschluss neuen Lauf statt Überschreiben verwenden. Fehler nur am Ursprung beheben. Ist die Technik nicht verfügbar, die fehlende Prüfung ausweisen.
- **Reporter.** `eingabe.json` im selben Ordner mit `"laufpflicht":true`, `activity_name`, `factors`, Textkapiteln und weiteren Quellen gemäß V2 erstellen. Das Kapitel `weather`, die Felder `area`, `question`, `target`, `as_of`, `summary`, Karten, Grafiken, Ersatzhinweise und deren Quellen weglassen. Der Renderer setzt Lage, Zeitabschnitte, fachliche Folge und Quellen sowie die übrigen geprüften Inhalte selbst ein. `conclusion` weglassen, wenn es das Fazit nur wiederholt. Quellenkürzel beibehalten. `python .agents/skills/alpine-report/scripts/render.py _temp/laeufe/ID/eingabe.json reports/Ziel.pdf` ausführen. Ausgabe auf Lesbarkeit und fachliche Übereinstimmung prüfen. Kein neuer Netzabruf. Bei Layoutänderungen neue Zieldatei wählen.

## V2 für neue Berichte
Statt `pages` die folgenden Felder auf oberster Ebene liefern. Der Renderer hält die Übersicht auf Seite 1, ordnet den Hauptteil unabhängig von der Eingabereihenfolge und bricht zwischen Blöcken um. Überschriften bleiben beim Folgebefund. Eine zu lange Übersicht oder einen übergroßen Einzelblock inhaltlich kürzen bzw. aufteilen.

- `area`, `target` (Kalenderdatum/Zeitfenster), `activity_name` (Aktivität und ggf. Variante), `as_of` (Stand mit Zeitzone), `question` (Originalfrage), `summary` (Kurzfazit) als Text. `factors` als Liste kurzer Texte, bei Ski zuerst Warnlage, dann Spitzen und praktische Unterschiede.
- `map` als beschrifteter `station_map`-Block. Nur bei unzugänglicher oder nicht nutzbarer Karte stattdessen `map_note` mit Grund und Ortsübersicht.
- `weather`, `history`, `activity`, `hazards`, optional `comparison` und `conclusion`, danach `sources` jeweils als nicht leere Liste von Blöcken. Standardblöcke: `{"text":"Befund und Deutung [1]"}`, `{"heading":"Teilraum"}`, `{"text":"[1] Anbieter, Produkt, Zeit","url":"https://example.org/"}`. In `sources` mindestens ein öffentlicher Link.
- In `weather` Bodenanalyse als `{"synoptic_map":"boden.png","title":"Bodenanalyse Europa","valid":"Datum, Uhrzeit UTC","provider":"Anbieter","license":"Lizenz, ggf. Ausschnitt","url":"https://example.org/","caption":"Was zeigen Isobaren und Fronten für die Region?"}`. Lokales PNG/JPEG; Quellenzeile wird verlinkt. Wenn ungeeignet oder nicht verfügbar, stattdessen `synoptic_note` auf oberster Ebene mit Grund und Quelle.

## Diagrammstandard
Pro Station/Vergleichspunkt dieselbe `station_id` in allen Reihen und HN-Blöcken verwenden, ersatzweise exakt denselben Reihennamen. Bis acht Stationsfarben in Reihenfolge des ersten Auftretens, beginnend mit Petrol, Indigo, Rost. Messung durchgezogen, Modellhistorie gepunktet, Prognose gestrichelt mit hell hinterlegtem Zeitbereich (`kind` exakt `Messung`, `Modellhistorie`, `Prognose`). Je Datenart eigener Abschnitt als separate Reihe. `scale_group` am Linienblock für gleiche Größen und gemeinsame y-Grenzen, z. B. `lufttemperatur`; bei inkompatiblen Einheiten getrennte Gruppen. Gleiche Vergleichszeiträume wählen.

Titel 13 pt, Legende und Kontext 10 pt, Achsen 9–11 pt, Kernaussage 11 pt. Werteachse mit Nullbezug, ganzzahlige 5/10/20er-Schritte oder Vielfache. Ortszeit und Einheit ausweisen, 00:00 durchgezogen mit Datum, 12:00 gestrichelt. Lange Zeiträume in lesbare Ausschnitte unterteilen. Zeitumstellung, Lücken und Messraster wie unten.

## Rein synthetischer Strukturtest im kompatiblen Altformat `pages`
Diese Daten und Links niemals als Recherche verwenden. Für einen echten Bericht die Seiten gemäß SKILL.md aufteilen und vollständig neu befüllen.

```json
{
  "area": "Testgebiet",
  "target": "02.01.2026",
  "as_of": "02.01.2026, 09:00 MEZ",
  "question": "Wie verändert sich die Temperatur am Testhang?",
  "pages": [
    {"title": "Verlauf am Testhang", "blocks": [
      {"heading": "Ausgangslage"},
      {"text": "Synthetische Messwerte für einen reinen Funktionstest [1]."},
      {"title": "Lufttemperatur", "unit": "°C",
       "context": "Teststation auf 1.850 m und Modellpunkt auf 1.900 m | MEZ | 02.01.2026",
       "series": [
         {"name": "Teststation [1]", "kind": "Messung", "step_min": 60,
          "data": [["2026-01-02T05:00+01:00",-6],["2026-01-02T06:00+01:00",-5],["2026-01-02T07:00+01:00",null],["2026-01-02T08:00+01:00",-4],["2026-01-02T09:00+01:00",-3]]},
         {"name": "Testmodell [2]", "kind": "Prognose", "step_min": 60,
          "data": [["2026-01-02T10:00+01:00",-2],["2026-01-02T11:00+01:00",0],["2026-01-02T12:00+01:00",1],["2026-01-02T13:00+01:00",1]]}
       ],
       "caption": "Um 07 Uhr fehlt der Messwert. Der Anstieg über 0 °C ist eine Modellprognose."}
    ]},
    {"title": "Einordnung und Belege", "blocks": [
      {"heading": "Aussagekraft"},
      {"text": "Das Beispiel enthält nur Lufttemperaturen. Der Oberflächenzustand bleibt offen."},
      {"heading": "Quellen im Test"},
      {"text": "[1] Teststation | 05 bis 09 Uhr MEZ", "url": "https://example.org/station"},
      {"text": "[2] Testmodell | Lauf 06 Uhr MEZ", "url": "https://example.org/modell"}
    ]}
  ]
}
```

Je Diagramm eine bis drei Reihen. Zeitpunkte je Reihe streng aufsteigend mit UTC-Offset. Alle Zeiten innerhalb eines Diagramms mit gleichem Offset angeben. Bei Zeitumstellung UTC nutzen und benennen. step_min ist der dokumentierte reguläre Zeitabstand in Minuten. Größere Abstände und null unterbrechen die Linie. Mindestens zwei belegte Werte pro Reihe. Für längere Zeiträume bei Bedarf fachlich sinnvolle, klar beschriftete Aggregate bilden. Keine gemeinsamen Achsen für inkompatible Größen. Bei sehr dichter Folge, langen Namen und kleinen Werteänderungen die Grafik auf Lesbarkeit prüfen. Kontext enthält Jahr, Zeitzone, Stationshöhe und bei Bedarf Prognoselauf. Klickbare Quellenblöcke sind nur für öffentliche HTTP(S)-URLs vorgesehen.

## Grafikblöcke für alle Disziplinen
Alle Grafiken benötigen `caption` mit konkreter Aussage und Quellenkürzel.

- `station_map`: lokaler Pfad zur nordorientierten topografischen PNG-/JPEG-Karte mit Weitergaberecht. Neue Karten mit `stations` im Lechtal-Stil erzeugen. `point` = geografisch projizierter Messpunkt, `box` = linke obere Ecke des Etiketts, beide in Originalbildpixeln ab links oben. `scale_px` ist die aus der Kartenprojektion ermittelte Länge für `scale_label`. Legende und Attribution in `caption`. Kein automatischer Kartenabruf. Bestehende vorbeschriftete Bilder ohne `stations` bleiben lesbar.
- Für gemessene Schneehöhe `hs_cm` als nichtnegative Zahl, sonst `value` als Text mit Einheit bzw. `nur T`. Bei gemeinsamem Messdurchgang Zeitfenster im Titel und `time` weglassen. Sonst für alle Stationen `time` angeben, bei mehreren Tagen inklusive Datum. `role` standardmäßig `station` (Petrol, Höhe erforderlich), für Ausgangspunkt `start` und Zielbereich `target` (Orange, `value` als Beschreibung). Verdeckte, kollidierende oder zu nahe Marker verschieben **nicht** den Messort: Ausschnitt oder Beschriftung ändern. Das Beispiel zeigt nur die Struktur, keine Recherchedaten.

```json
{"station_map":"karte.png","title":"Schneehöhen | 29.12.2026, MEZ [1]",
 "scale_px":96,"scale_label":"5 km",
 "stations":[
   {"name":"Tal","height_m":1100,"hs_cm":12,"time":"07:00","point":[210,140],"box":[30,155]},
   {"name":"Kamm","height_m":2200,"value":"nur T","time":"mittags","point":[450,160],"box":[475,90]}],
 "caption":"T = Temperaturstation. Karte: Anbieter und Lizenz. Eigene Markierungen."}
```
- `sectors`: Liste eindeutiger Richtungen aus N, NO, O, SO, S, SW, W, NW. `title` nennt das amtliche Problem, `context` Region, Höhenband, Zeit und Quelle. Getrennte Rosen pro Kombination; ohne belastbare Sektoren Text verwenden.
- `intervals`: bis sieben chronologische, gleich lange und nicht überlappende HN-Intervalle als `[Beginn, Ende, cm]` mit ISO-Zeiten samt einheitlichem Offset. Fehlende Werte `null`, echte Null als `0`. `context` nennt Station, Höhe, Jahr, Zeitzone, Messverfahren und Quelle. Keine rollierenden Mehrtagessummen als Tagesmengen.

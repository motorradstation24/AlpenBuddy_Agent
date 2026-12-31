# AlpenBuddy – Quellenreferenz für eigenständige alpine Verhältnisserecherche
**Stand 31.12.2026** · 85 Quellen im Alpenraum (AT, CH/FL, DE, IT, FR, SI). Die Prüfstände der einzelnen Quellen sind separat angegeben.

## Zweck
Eigenständige **Recherche- und Datenquellenreferenz** für einen fachlich geskillten Agenten, kein fertiger Crawler und keine Tourenbewertung. Die vorhandenen AlpenBuddy-Skills für alpine Meteorologie, Lawine, Skitour, Eisklettern, Mixed, Fels, Firn/Eis/Nordwände bleiben die fachliche Interpretationsgrundlage. Der Agent soll selbstständig Originaldaten finden, auswählen, zeitlich und räumlich prüfen und mit genau diesen Skills auswerten. Kein Repositoryzugriff erforderlich.

Der Katalog enthält wesentliche kostenlos einsehbare oder für private Nutzung kostenfrei abrufbare Quellen aller Alpenländer. Er ist **nicht** das vollständige Inventar jedes privaten Messnetzes, jeder Webcam oder jeder Quelle. Öffentlich einsehbar ist nicht automatisch Open Data oder frei automatisierbar. Ein kostenfreier Benutzeraccount kann nötig sein. Keine Bezahlschranken, Anmeldung, CAPTCHA, Verschlüsselung oder Zugangsbeschränkung umgehen.

Das [Quellenregister](AlpenBuddy_Quellenregister_2026-12-29.json) ordnet die Quellen über `region_routing` den Gebieten zu. Ergänze bei Bedarf Quellen aus `all_optional` und weitere geeignete Originalquellen. Das optionale Feld `clusters` erleichtert die fachliche Auswahl. Einträge ohne Cluster bleiben nutzbar.

### Legende
- GET_200_2026-12-29: tatsächlicher HTTP-GET mit brauchbarer JSON/XML-Struktur, nicht bloß eine Webseite. Bei Forecasts bedeutet BEISPIEL ein konkreter Abruf, nicht Prüfung aller Parameter/Modelle. Vor Nutzung erneut Datum, Gültigkeit und Payload prüfen.
- GET_200_2026-12-28_V2: bereits bei der Stationenkatalog-Recherche geprüft (mindestens Katalog/Bulk oder repräsentativer Datenabruf, nicht jeder Einzelpfad).
- DOKUMENTIERT: Originaldokumentation bestätigt Zugriff/Produkt, nicht alle Requests getestet.
- WEB_DOKUMENTIERT: öffentlich lesbare Originalseite/Portal; keine automatisierte Schnittstelle garantiert.
- P0: bevorzugte Quelle, falls geografisch und fachlich passend; P1: Ergänzung/lokale Vertiefung; P2: Orientierung/sekundärer Vergleich.
- Quell-IDs sind stabile Katalogschlüssel, nicht Stations- oder Regions-IDs der Betreiber.

## Rechercheworkflow – verbindlich für jede Tour
1. **Aufgabe präzisieren:** Zielzeitfenster in UTC und lokaler Zeit, Aktivität, Region, GPX/Route (oder konkrete bekannte Angaben), Zustieg, Hauptlinie, Abstieg; min/max Höhe, Höhenbänder, Expositionen, Hangneigung, Geländeformen, Gletscher/Spalten, exponierte Grate und Ausweichmöglichkeiten. Fehlt GPX: nicht vortäuschen, Route grob beschreiben und Genauigkeit kennzeichnen.
2. **Amtliche Warninformationen:** Alle durchquerten Warnregionen per EAWS-/SLF-Polygon und nativer Region-ID ermitteln. Datum/Zeitraum/Issue-Time kontrollieren. Lawinenlagebericht (falls relevant) und amtliche Wetterwarnungen der Zielzeit abrufen. Ist der Zieltag noch nicht publiziert, keine heutige Stufe für morgen ausgeben; ausdrücklich Prognose-/Datenlücke. Fehlende gültige amtliche Warnung ist nicht Stufe 0.
3. **Meteorologische Situation:** regionalen Bergwetterbericht plus synoptischen Kontext (Hoch/Tief, Front, Strömungsrichtung, Stau/Föhn, Luftmassenwechsel, Druck- und Temperaturschichtung) abrufen. Modellquelle und Lauf nennen; nicht zwei Websites mit gleichem Modell als unabhängige Modelle werten.
4. **Rückblick und aktuelle Messwerte:** Relevante Höhen-/Expositionsbereiche über Stationsdaten prüfen; primär Originalbetreiber, AlpineMeteo ergänzend. Üblicher Recherchehorizont 3–7 Tage; bei Eis, Firn, Altschnee, längerem Aufbau/Abbau je nach Skill 7–14 Tage oder länger. Witterungswechsel, Neuschnee, Regen, Windverfrachtung, Nullgradgrenze, Frost-/Tauphasen, Strahlung, Schneehöhe, Temperaturminimum/-maximum und fehlende Zeitabschnitte dokumentieren.
5. **Vorhersage:** stündliches Wetterprofil für auf-/absteigende Höhenabschnitte im tatsächlichen Zeitfenster; mehrere sinnvoll unterschiedliche Modelle oder Ensemble-Spanne. Regionale hochauflösende Modelle bevorzugen. Wind am Grat/Pass nicht aus windgeschütztem Talwert ableiten. Modelle können Extremwerte, Föhn und lokale Stau-/Abschattungseffekte unterschätzen.
6. **Schnee und konkrete Verhältnisse:** falls relevant Modellschneekarte, Satellitenbild, Schneeprofile, Ereignismeldungen, Webcam und datierte Begehungsberichte vergleichen. Gletscher-/Bergschrund-/Eis-/Felszustand niemals aus Wetterwerten allein folgern. Bei Webcam Aufnahmezeit, Standort, Blickrichtung und sichtbaren Ausschnitt dokumentieren; Bericht auf tatsächliches Begehungsdatum, genaue Route, Höhe und Exposition überprüfen. Fehlende Berichte sind keine Aussage zur Sicherheit.
7. **Lawinenbezug** · Sobald Schnee im Einzugsgebiet eine Rolle spielt, [Lawinen-Mantra und GKMR+M](../knowledge/avalanche/dav_lawinenmantra.md), [Problemanalyse](../knowledge/avalanche/lawinenproblem_analyser.md) und [ATHM, CAT und ATH](../knowledge/avalanche/terrain_layers.md) anwenden. Das gilt auch für Zustieg, Standplätze und Abstieg bei Klettertouren. Bei Gebietsfragen nach Höhe, Exposition und Zeit gliedern. Bei konkreter Linie je Schlüsselstelle prüfen. Erst belegen, dann folgern. Die Entscheidung bleibt beim Nutzer.
8. **Fachliche Auswertung** · Die passenden Aktivitätsskills zusammenführen. Messung, Modell/Analyse, amtliche Einstufung, Community-Beobachtung und eigene Schlussfolgerung getrennt führen. Widersprüche erklären, alternative Erklärung und Unsicherheit nennen, Datenlücken sichtbar halten. Keine Tourenfreigabe ableiten; regionale Gefahrenstufe nicht auf Einzelhang übertragen. Schlussfolgerung beinhaltet nötige Vor-Ort-Kontrollen und Abbruchkriterien aus den Skills.

### Lageberichte für die Tour auswerten

- **Wetter** · Beginne mit der professionellen Lageeinschätzung für den Alpenraum, der passenden Ost- oder Westalpenprognose und dem Regionalbericht. Prüfe je Abschnitt Ausgabe, Gültigkeit, Höhen und räumliche Abdeckung. Beschreibe, wie sich das Wetter bis zum Rückweg entwickelt und was das vor Ort bedeutet.
- **Gegenprüfung** · Vergleiche Vorgeschichte und Istzustand mit geeigneten Stationsverläufen. Prüfe die entscheidende Prognose anhand eines unabhängigen Modellverlaufs oder einer unabhängigen Fachprognose. Verfolge gemeinsame Ursprünge. Bei Abweichungen oder entscheidenden lokalen Fragen werte die Daten selbst aus. Kennzeichne fehlende Gegenbelege und die verbleibende Unsicherheit.
- **Lawinen** · DAV_LAWINEN und EAWS helfen bei der Wahl des Warndienstes. Für Österreich gibt es AT_LAWINEN, für die in AINEVA_BULLETINS genannten Regionen Italiens die AINEVA-Übersicht. Öffne den regionalen Originalbericht samt Freitext, prüfe Ausgabe, Revision, Gültigkeit, Höhen und Tagesgang. Die Links unter `bulletin_pages` ergänzen die strukturierten Daten. Übernimm ausschließlich die veröffentlichte Gefahrenstufe für den passenden Zeitraum. Trenne amtliche Tendenz und eigene Übertragung auf die Route.

### Quellenwahl nach Region (Primärroute)
| Region | Amtlicher Lawinenbericht | Messungen (Auswahl) | Prognose / Großwetter / Schnee |
|---|---|---|---|
| AT Tirol/Kärnten | LWD_EUREGIO | GSA_TAWES, LWD_OBSERVATIONS | GSA_FORECAST, GSA_INCA, GSA_BERGWETTER, GSA_SNOWGRID |
| AT Salzburg | LWD_SALZBURG | GSA_TAWES, Landes-LWD | GSA_FORECAST, GSA_BERGWETTER, GSA_SNOWGRID |
| AT OÖ/NÖ/Vorarlberg/Steiermark | passende LWD_*-ID | GSA_TAWES, Landes-LWD | GSA_FORECAST, GSA_INCA, GSA_SNOWGRID |
| DE Bayern | LWD_BAYERN | BAYERN_LWD_STATIONS, BAYERN_HND, DWD_CDC | DWD_NWP, DAV_BERGWETTER, DWD_RADOLAN |
| CH/FL | SLF_BULLETIN (Region verifizieren) | SLF_IMIS, METEOSWISS_SMN | METEOSWISS_FORECAST, SLF_SNOWMAPS, METEOSWISS_RADAR |
| IT Südtirol/Trentino | LWD_EUREGIO | SOUTH_TYROL_STATIONS, TRENTINO_ARCHIVE | SOUTH_TYROL_FORECAST, TRENTINO_WEATHER, OPEN_METEO_FORECAST |
| IT Piemont | AINEVA_PIEMONTE | ARPA_PIEMONTE | PIEMONTE_WEATHER, OPEN_METEO_FORECAST |
| IT Aostatal | AINEVA_AOSTA | AOSTA_DATAVIEW | AOSTA_HIGH_MOUNTAIN, OPEN_METEO_FORECAST |
| IT Lombardei | AINEVA_LOMBARDIA | LOMBARDIA_SENSORS | LOMBARDIA_WEATHER, OPEN_METEO_FORECAST |
| IT Veneto | AINEVA_VENETO | VENETO_STATIONS | VENETO_BERGWETTER, OPEN_METEO_FORECAST |
| IT Friaul | AINEVA_FVG | FVG_PROTEZIONE | FVG_MOUNTAIN, OPEN_METEO_FORECAST |
| FR Alpen | MF_BERA | MF_OBSERVATIONS, MF_NIVO | MF_MONTAGNE, OPEN_METEO_FORECAST |
| SI Alpen | ARSO_LWD | ARSO_STATIONS | ARSO_MOUNTAIN, OPEN_METEO_FORECAST |
| Alle, falls geeignet | EAWS_REGIONS, SLF_REGIONS | ALPINEMETEO, offizielle lokale Netze | ECMWF_CHARTS, DAV_BERGWETTER, OeAV_BERGWETTER, METEOALARM, COPERNICUS_FSC; Modelle/Ensemble ergänzend |

### Recherchebedarf je Tourentyp – KEINE neuen Bewertungsregeln
| Aktivität | Zusätzlich zum allgemein gültigen Workflow zu recherchieren |
|---|---|
| Skitour | Gültiger LWD inkl. Problem/Exposition/Höhe, HS, HN (24/48/72h), Schneefallgrenze, Windverfrachtung, Regen, Strahlung, zeitabhängige Erwärmung, Schneedeckenaufbau, jüngste Lawinenereignisse und Spuren nur als Beobachtung. |
| Eisklettern | Temperaturgeschichte am Zustieg und in der Höhenlage der Eisroute, Frost-/Tauzyklen, Niederschlag und Phasenwechsel, Besonnung, Wind, Wasserzufuhr soweit beobachtbar, jüngste Eisberichte/Fotos; Lawinen oberhalb/Einzugsgebiet nicht vergessen. Wetter beweist keine Eisfestigkeit/Tragfähigkeit. |
| Mixed / alpine Nordwand | Frost-/Tauhistorie, Schneeauflage, Niederschlagsphase, Windtransport, Strahlung/Abschattung, konkrete Berichte über Graspolster, Fels und Eisauflagen, Steinschlag-/Lawineneinzugsgebiete. Lokale Verankerung und Haftung nicht modellbasiert behaupten. |
| Felsklettern | Niederschlagsverlauf, relative Feuchte/Taupunkt, Bewölkung, Strahlung/Trocknungsfenster, Temperatur/Wind, konkrete Wandexposition, Feuchte-/Nässebeobachtungen, Gewitterlage. Kein universeller Trocknungszeit-Grenzwert ohne Skill/Material. |
| Firn / Eiswand / Hochtour | Nachtfrost und Tageserwärmung, Nullgradgrenze, Wolken-/Strahlungsbilanz, Schnee-/Regenphase, Wind, Firn-/Schneebedeckung und aktuelle Gletscherberichte (Spalten/Bergschrund/Steinschlag), Wetterzeitfenster und Rückzug. Schnee-/Satellitenkarten zeigen keine Gletschertragfähigkeit. |

### Physikalische Größen: einheitliche Semantik
- HS = gesamte Schneehöhe am Messpunkt (cm); HN = Neuschneehöhe über definiertes Zeitfenster (cm), gemessen oder modelliert kennzeichnen. Delta HS (z. B. 24h) ist **nicht** HN: Setzung, Schmelze, Wind, Sensorfehler wirken. SWE = Schneewasseräquivalent (mm Wasser bzw. kg/m²; ggf. Umrechnung nach Produkt). Niederschlag in mm nicht einfach mit cm Neuschnee gleichsetzen.
- Lufttemperatur, Oberflächen-/Schneetemperatur und Modell-Skin-Temperatur voneinander trennen (°C); Taupunkt und Feuchte sind andere Größen. Nullgradgrenze der freien Atmosphäre und Schneefallgrenze nicht gleichsetzen; Bodentemperatur an sonnigem Hang nicht aus 2m-Lufttemperatur ableiten.
- Windrichtung ist meist meteorologische Herkunftsrichtung (0/360° N), Geschwindigkeit/Böen in m/s oder km/h nach Quelleneinheit (1 m/s = 3,6 km/h); Messhöhe/10m-Modellwert unterscheiden. Strahlung W/m² vs J/m² und Niederschlagssummen mit Akkumulationsintervall eindeutig kennzeichnen.
- Kritische Höhen können in CAAML auch symbolisch sein (treeline), nicht pauschal in Meter umwandeln. Fehlende Aspekte oder Problemfelder nicht als keine Gefahr deuten. EAWS 1–5: low, moderate, considerable, high, very_high (Anbieter-Namen prüfen). SLF-Unterstufen getrennt beibehalten; GM1–10 sind anbieterabhängige Gefahrenmuster (nicht identisch mit Lawinenproblemen).
- Fehlender Messwert bleibt null; keine leere Zahl als 0 lesen. Negative HS, Ausreißer, unplausible oder zukünftige Zeitstempel markieren, Originalwert behalten. Ein Zeitpunkt lastseen einer Station ist nicht der Zeitpunkt jedes Messwerts. Doppelte Stationen/Modelle als gleiche Quelle kennzeichnen.

## Spezialzugänge und Abrufbeispiele
### AlpineMeteo – vorhandene Stationskataloge weiterverwenden
- [Stationskatalog V2 ZIP (3.104 Originalstationen)](https://chatgpt.com/library?file_id=libfile_cce1149e24308191a3f307ae2aee4f27&account_id=personal); enthält CSV, stations.json, endpoints.json und separate Betreiberzugänge.
- [CSV V2](https://chatgpt.com/library?file_id=libfile_bef9589189c081919dcca202fe63c640&account_id=personal); [401er-Einzelaudit, Zwischenstand](https://chatgpt.com/library?file_id=libfile_df01bb9419208191b4a58862669c6df3&account_id=personal). Der Zwischenstand ist kein finaler Quellenabgleich.
- Am 28.12.2026: 3.104 eindeutige IDs, 2.703 in mindestens einem Kartenfeed; 1.149 HS, 1.133 HS-Differenz, 328 Oberflächentemperatur, 2.517 Lufttemperatur, 1.504 Wind, 1.158 Böen, 1.490 Windrichtung, 263 potenzielle Reifindikatoren. Das sind Snapshotzahlen, keinerlei Garantie für den heutigen Bestand oder Sensorverfügbarkeit. 1.078 Stationen hatten unabhängige alternative Betreiberzugänge im V2-Join, nicht die zweifelsfrei belegten ursprünglichen Datenlieferanten. 401 ohne Kartenwert im Snapshot, nicht automatisch stillgelegt.
- Abruf jeweils eine Datei pro Layer; Join auf _internalid. V2 enthielt 20 Stationen mit verdächtigen Werten und 246 stationsweiten Zeitstempeln > Abruf+10min. Originaldaten erhalten; nicht ungeprüft verwenden.

| Größe | URL | JSON-Feld / Einheit |
|---|---|---|
| Stationen | https://alpinemeteo.com/data/station.json | _internalid, _name, _latitude, _longitude, _altitude, _lastseen |
| Wind | https://alpinemeteo.com/data/vw.json | _vw km/h |
| Böe | https://alpinemeteo.com/data/vwmax.json | _vwmax km/h |
| Lufttemperatur | https://alpinemeteo.com/data/ta.json | _ta °C |
| Oberflächentemperatur | https://alpinemeteo.com/data/tss.json | _tss °C |
| Schneehöhe | https://alpinemeteo.com/data/hs.json | _hs cm |
| HS-Differenz 24h | https://alpinemeteo.com/data/hs24h.json | _hsd cm |
| Reifindikator | https://alpinemeteo.com/data/surfacehoar.json | Mitgliedschaft, keine Messzahl |
| Windrichtung | https://alpinemeteo.com/data/dw.json | _dw ° |

Metadaten je ID: https://alpinemeteo.com/alpinemeteoapi/v1/station/ + Original-ID. Historische Einzel-API verschlüsselt Messwerte; nicht als nutzbare Historienquelle einplanen, nicht entschlüsseln. Für aktuelle Kartenwerte reicht Bulk, falls Nutzung geklärt. Für 3–14 Tage Rückblick bevorzugt Betreiberhistorie verwenden oder erlaubte Bulk-Snapshots prospektiv speichern. In V2 ist nur regionale/per Messnetz nachgewiesene Zuordnung enthalten. AlpineMeteo ist kein unabhängiger Zeuge neben seinem Ursprungsnetz.

### CAAML – Lawinendaten fachgerecht lesen
Offizielle Schema-Referenz: https://caaml.org/Schemas/BulletinEAWS/v6.0/json/CAAMLv6_BulletinEAWS.json (über Euregio-Doku verlinkt; direkter Schemaabruf nicht separat getestet). Payload beginnt bei getesteten Diensten mit bulletins[]. Je Bulletin: bulletinID, publicationTime, validTime.startTime/endTime, regions[].regionID, dangerRatings[] (mainValue, elevation, validTimePeriod), avalancheProblems[] (problemType, aspects[], elevation, validTimePeriod, ggf. dangerRatingValue, snowpackStability, frequency, avalancheSize, comment), snowpackStructure, avalancheActivity, tendency, customData. Optionale Felder nicht erfinden.
- In Euregio tatsächlich beobachtet: customData.LWD_Tyrol.dangerPatterns mit DP1, DP6 als Beispiel. Nicht generell in allen Diensten vorhanden. Keine Ableitung von GM aus Codes, wenn der Dienst sie nicht veröffentlicht.
- SLF API unterstützt versionsabhängige Abfragen und GeoJSON. Siehe Swagger/OpenAPI. Offizielle Regionen per SLF_REGIONS.
- AINEVA Index (mehrere Regionen): https://bollettini.aineva.it/albina_files/latest/ . Deutschland, alle sieben alpinen österreichischen Länder (Kärnten/Tirol im Euregio-Feed), Schweiz und fünf italienische AINEVA-Alpenregionen plus Südtirol/Trentino wurden als CAAML-Bulk-Zugriff geprüft. Frankreich XML mit Konto; Slowenien HTML. Je Payload anhand Zeit und Regions-ID prüfen, nicht anhand bloßer HTTP-Antwort.
- Region-ID räumlich auf jeden relevanten Routenabschnitt abbilden. Bei unterschiedlichen Höhen-/Zeitstufen beide erfassen. Nicht obere Stufe der gesamten Warnregion blind auf Talsegment oder umgekehrt übertragen; mögliche Lawinenausläufe von oben berücksichtigen.

### Stationsmessungen (Originalquellen)
- GeoSphere API Metadaten: https://dataset.api.hub.geosphere.at/v1/station/current/tawes-v1-10min/metadata . Konkrete 10min-Parameter im Katalog prüfen (z.B. TL, TP, RF, FF, DD, FFX, SCHNEE, GLOW, RR, P). Mehrere station_ids/parameters in einem Request; historische Variante mit start/end gemäß API-Doku.
- MeteoSwiss Inventar: https://data.geo.admin.ch/ch.meteoschweiz.ogd-smn/ogd-smn_meta_datainventory.csv ; Parameter: https://data.geo.admin.ch/ch.meteoschweiz.ogd-smn/ogd-smn_meta_parameters.csv ; Stationen: https://data.geo.admin.ch/ch.meteoschweiz.ogd-smn/ogd-smn_meta_stations.csv ; Beispiel Adelboden: https://data.geo.admin.ch/ch.meteoschweiz.ogd-smn/abo/ogd-smn_abo_t_now.csv . Stationen/Granularität aus Katalog, nicht über Namen raten.
- SLF Stationsdaten/Data Service: https://www.slf.ch/en/services-and-products/slf-data-service/ ; Historie nach angebotenen Produkten, Live-Zugriff über dort genannte API und Zugangsbedingungen. Nicht behaupten, dass alle Live-Werte offen ohne Anmeldung verfügbar sind.
- FVG: https://monitor.protezionecivile.fvg.it/api/sensors und https://monitor.protezionecivile.fvg.it/api/measures/latest . Native station_id/sensor_id; einzelne Reihen über Swagger.
- Piemont: https://utility.arpa.piemonte.it/api_realtime/data_pie?station_code=001&page_size=1 ; https://utility.arpa.piemonte.it/api_realtime/pie_neve?station_code=001 (beide Beispiel abrufbar am 28.12.). Paging, Datum und Units laut Doku.
- Trentino: https://archivio.meteotrentino.it/share/catalog/series.json ; https://archivio.meteotrentino.it/share/catalog/summary.json . Pfade per station+code ermitteln, nicht raten. Parquet-Historie auswählen; Zeitkonvention Sonnenzeit beachten.
- Aosta: https://presidi2.regione.vda.it/str_dataview_download ; offizielle Stationen und Werte; automatisierte Formularabfrage nicht in diesem Auftrag getestet.
- Südtirol: categoryId 3 Berg, 1 Tal; 2 Hydro. Regionale Stationen mit Betreiber-ID, nicht mit AlpineMeteo-ID. Ggf. identische Station über mehrere Portale deduplizieren.

### Punktprognose als Einstieg (private, niedrige Abruflast)
Beispiel-URL geprüft am 29.12.2026:
https://api.open-meteo.com/v1/forecast?latitude=47.1&longitude=11.2&hourly=temperature_2m,precipitation,snowfall,snow_depth,freezing_level_height,wind_speed_10m,wind_direction_10m,wind_gusts_10m,relative_humidity_2m,cloud_cover&forecast_days=1
Für echte Tour WGS84 der relevanten Abschnitte/Höhen verwenden; konkrete Modellwahl und Höhenparameter gemäß Doku; UTC/Zeitzone explizit setzen. Mehrere repräsentative Koordinaten und Zeitbereiche bündeln. Abrufquote ist gewichtet und nicht gleich Anzahl HTTP-Requests. Aktuelle Limits (10.000 Calls/Tag privat laut Pricing): https://open-meteo.com/en/pricing. 5.000 Stationen alle 10min als Einzelprognose wären überdimensioniert; Prognoseabruf nach Modelllauf/Zieltour, Messdaten separat in Bulk.

## Nachvollziehbare Recherche-Ergebnisse: Datenstruktur
Agent liefert je Tour eine Evidenzliste (maschinenlesbar oder Tabelle), nicht bloß einen Text. Folgende Felder sind verbindlich, soweit bekannt:
- source_id (Katalog-ID), publisher, actual_url (wirklich benutzte URL), source_type (measurement, model_forecast, model_analysis, official_bulletin, observation, community, terrain), upstream_model/network, native_id (station/region/report/forecast-run), retrieved_at_utc, issued_at, valid_from/to, observed_at (bei Messung), model_run_at, lead_time_h.
- location (WGS84), elevation_m, exposure (nur wenn bekannt), distance_to_route_m und elevation_delta_m bei Stationsbezug; region_ids/route_segments; parameter, value, unit, aggregation_window und raw_value; null wenn unbekannt.
- qc (valid/suspect/missing/stale/not_applicable), uncertainty_reason, source_access (open/registered/web_only), evidence_excerpt (kurzer belegender Auszug oder Datei/JSON-Pfad), limitations, independent_group (Netz-/Modellfamilie).
- Von den Daten abgeleitete Aussagen separat mit evidence_ids, Skill/Regelreferenz, Begründung, Unsicherheit und Abweichungen. Bei Gegenbelegen beide darstellen. Keine scheinpräzise Zahl/Note ohne nachvollziehbare Begründung.
- Definiere missing als unbekannt, stale als für das Zielzeitfenster nicht hinreichend frisch, not_applicable nur mit fachlicher Begründung. Gültige Warnung fehlt ≠ geringe Gefahr. Keine unüberprüfte Vorhersage als Messung.

### Mindestbelege pro Bewertung
1. Gültiger relevanter amtlicher Lagebericht (wenn schneebedecktes Gelände/Lawineneinzugsbereich relevant) oder ausdrücklich fehlend.
2. Regionaler Bergwetterbericht und zeitlich passende Modellprognose mit Lauf, Gültigkeit und Unsicherheit. Nutze verfügbare Stundenwerte für die Passagezeiten. Fehlt der Bericht, rekonstruiere die Lage aus Fach- und Messdaten und weise die Lücke aus.
3. Repräsentative reale Wetterstations-Zeitreihen oder qualifizierte Angaben, warum keine geeignete Messung verfügbar ist; Höhenunterschied/Stationslage und Messalter.
4. Schnee-/Eis-/Felszustand soweit überhaupt überprüfbar: Beobachtung, Profil, Karte, Bericht, Modell und/oder explizit unbekannt. Bei nicht beobachteten konkreten Schlüsselstellen keine freihändige Tatsachenbehauptung.
5. Amtliche Wetterwarnungen, wenn relevant; räumliche Abdeckung, Zeit, Modell/Gelände und Datenlücke benennen.
6. Bei Lawinenbezug pro Schlüsselstelle tatsächliche Kartenabdeckung, Planungshilfe, lokalen Mechanismus, Konsequenzen, Wirksamkeit möglicher Maßnahmen, Faktor Mensch und verbleibende Unsicherheit zeigen. Fehlende Daten jeweils kurz an der betroffenen Stelle nennen.

### Technische Routine für einen einzelnen Agenten
- Amtliche Bulletin-JSON zuerst; Bulk-Dateien einmal je Gebiet und Sprache, für alle Touren gemeinsam wiederverwenden. Vor Bewertung und vor Ausgabe Aktualität prüfen; Gültigkeit und Aktualisierungszeit sind maßgeblich.
- Stationskatalog lokal cachen; nur definierte relevante Höhen-/Entfernungsbereiche und Messgrößen auswählen. Nicht einfach nächstgelegene Station nehmen. Höheninterpolation nur transparent, mit Unsicherheit und physikalischem Grund; kein Ersatz für reale Exposition.
- Forecasts pro Region, repräsentativem Gipfel-/Talpunkt und Modelllauf bündeln; keine Abfrage pro Stations-ID. Bei regionalem GRIB nur notwendige Ausschnitte/Parameter, keine unnötigen vollen Gitter. Satellit/Wetterradar nur zum benötigten Zeitpunkt.
- APIs nach Betreiberregeln abrufen: eindeutiger User-Agent, Timeout, Retry mit exponentiellem Backoff, 429/Retry-After respektieren, ETag/If-Modified-Since soweit unterstützt, keine parallele Massenabfrage. Keine verdeckten, geschützten oder nicht freigegebenen Schnittstellen. Private Nutzung ändert nicht automatisch diese Regeln.
- Bei Fehler: gleiche amtliche Quelle via offizieller Website/HTML/PDF suchen oder dokumentierte Alternative derselben Region; not_available protokollieren. Kein Erfinden, kein fremder Bericht für eine andere Region. Auf Quellenportalen eingeblendete Modelldaten nicht als zusätzliche unabhängige Messung zählen. 
- Webcams/Bilder/Community nur bei konkretem Erkenntnisgewinn; keine Dauercrawler ohne geklärte Nutzungsrechte. Bei nicht zugänglicher Anmeldung nur öffentlich zugängliche Daten, Zugriffslücke dokumentieren.
- Datenfrische nach Informationsart: aktuelle Messung nur mit Messzeit; Modell nur mit Run/Gültigkeit; Bulletins nur im gültigen Zeitfenster; ältere Profile/Begehungen nach jüngsten Wetteränderungen neu einordnen. Alte Daten nicht unkritisch als aktuelle Situation darstellen.
- Für sicherheitsrelevante Anwendung bleiben amtlicher Originalbericht und Vor-Ort-Beurteilung maßgeblich. Eine KI-Bewertung kann unterstützen, nicht einen Hang, Gletscher oder eine Eisroute freigeben.

## Quellenregister mit konkreten Zugängen
Die folgenden 85 Einträge entsprechen dem [JSON-Register](AlpenBuddy_Quellenregister_2026-12-29.json). Mehrere Zugänge zu einem Bericht zählen als eine Quelle.

### Amtliche Lawinenberichte und Standards (16)

**LWD_EUREGIO – Lawinen.report / Euregio** (P0; AT Tirol/Kärnten; IT Südtirol/Trentino)

- Zugriff: [Öffentliches CAAMLv6 JSON](https://static.avalanche.report/bulletins/latest/EUREGIO_de_CAAMLv6.json) · [Originaldokumentation](https://lawinen.report/more/open-data)
- Berichte und Portale · [Übersicht](https://lawinen.report/bulletin/latest) · [Gesamtausgabe](https://lawinen.report/simple/EUREGIO_de.html) · [AT-Tirol](https://lawinen.report/simple/AT-07_de.html) · [AT-Kaernten](https://lawinen.report/simple/AT-02_de.html) · [IT-Suedtirol](https://avalanche.report/simple/IT-32-BZ_de.html) · [IT-Trentino](https://avalanche.report/simple/IT-32-TN_de.html)
- Enthält: Gefahrenstufen, Höhen, Expositionen, Probleme, Schneedeckenaufbau, Tendenz, Gültigkeit; GM ggf. customData.LWD_Tyrol.dangerPatterns
- Grenzen: CC BY 4.0 für eigene Berichte; fremde aggregierte Berichte nicht automatisch abgedeckt; User-Agent, Fair Use, Regionen aus Payload prüfen
- Verifikation: GET_200_2026-12-29

**LWD_SALZBURG – LWD Salzburg** (P0; AT Salzburg)

- Zugriff: [Öffentliches CAAMLv6 JSON](https://static.at-05.lawinen-warnung.eu/bulletins/latest/AT-05_de_CAAMLv6.json) · [Originaldokumentation](https://static.at-05.lawinen-warnung.eu/simple/AT-05_en.html)
- Berichte und Portale · [AT-Salzburg](https://lawine.salzburg.at/)
- Enthält: Gefahrenstufen, Höhen, Expositionen, Probleme, Bericht, Gültigkeit
- Grenzen: Nutzungsbedingungen des zuständigen LWD prüfen; nicht mit Wetterstationen verwechseln
- Verifikation: GET_200_2026-12-29

**LWD_OBEROESTERREICH – LWD Oberösterreich** (P0; AT Oberösterreich)

- Zugriff: [Öffentliches CAAMLv6 JSON](https://static.at-04.lawinen-warnung.eu/bulletins/latest/AT-04_de_CAAMLv6.json) · [Originaldokumentation](https://oberoesterreich.avalanche-warnings.eu/)
- Berichte und Portale · [AT-Oberoesterreich](https://oberoesterreich.avalanche-warnings.eu/)
- Enthält: Bulletin, Problem, Exposition, Höhenlage, Gültigkeit
- Grenzen: Ausgabedatum und Regionsabdeckung prüfen; Betreiberbedingungen prüfen
- Verifikation: GET_200_2026-12-29

**LWD_NIEDEROESTERREICH – LWD Niederösterreich** (P0; AT Niederösterreich)

- Zugriff: [Öffentliches CAAMLv6 JSON](https://static.at-03.lawinen-warnung.eu/bulletins/latest/AT-03_de_CAAMLv6.json) · [Originaldokumentation](https://www.geosphere.at/de/themen/katastrophenschutz/lawinen)
- Berichte und Portale · [AT-Niederoesterreich](https://www.lawinenwarndienst-niederoesterreich.at/infos/lawinenwarnbericht-albina/index.html)
- Enthält: Bulletin, Problem, Exposition, Höhenlage, Gültigkeit
- Grenzen: Betreiberbedingungen prüfen
- Verifikation: GET_200_2026-12-29

**LWD_VORARLBERG – LWD Vorarlberg** (P0; AT Vorarlberg)

- Zugriff: [Öffentliches CAAMLv6 JSON](https://static.at-08.lawinen-warnung.eu/bulletins/latest/AT-08_de_CAAMLv6.json) · [Originaldokumentation](https://www.lawinen-warnung.eu/)
- Berichte und Portale · [AT-Vorarlberg](https://warnung.vorarlberg.at/vtgdb/dist/index.html)
- Enthält: Bulletin, Problem, Exposition, Höhenlage, Gültigkeit
- Grenzen: Betreiberbedingungen prüfen
- Verifikation: GET_200_2026-12-29

**LWD_STEIERMARK – LWD Steiermark** (P0; AT Steiermark)

- Zugriff: [Öffentliches CAAMLv6 JSON](https://static.at-06.lawinen-warnung.eu/bulletins/latest/AT-06_de_CAAMLv6.json) · [Originaldokumentation](https://lawine-steiermark.at/content/api/open_data_stmk.html)
- Berichte und Portale · [AT-Steiermark](https://lawine-steiermark.at/lawinenbericht/aktueller-lagebericht)
- Enthält: Bulletin, Lawinenprobleme, Höhen/Expositionen, Gültigkeit; Lizenzseite auch Messungen, Profile, Ereignisse
- Grenzen: CC BY 4.0, jeweils Originalquelle angeben
- Verifikation: GET_200_2026-12-29

**SLF_BULLETIN – WSL/SLF** (P0; CH; ggf. FL nach Regions-ID)

- Zugriff: [Dokumentierte JSON/GeoJSON API](https://aws.slf.ch/api/bulletin/caaml/de/json) · [Originaldokumentation](https://aws.slf.ch/api/bulletin/caaml)
- Berichte und Portale · [CH-FL](https://whiterisk.ch/de/conditions)
- Enthält: CAAML, Gefahrenstufe ggf. Unterstufe, Problem, Höhe, Exposition, Gültigkeit, Text, nächste Aktualisierung; v5 auch Listen/Archive
- Grenzen: CC BY 4.0; offizielle Warnregionen separat; activeAt und gültige Zeit prüfen
- Verifikation: GET_200_2026-12-29

**LWD_BAYERN – LWD Bayern** (P0; DE Bayern)

- Zugriff: [Öffentliches CAAMLv6 JSON/XML](https://static.de-by.lawinen-warnung.eu/bulletins/latest/DE-BY_de_CAAMLv6.json) · [Originaldokumentation](https://lawinenwarndienst.bayern.de/presse/)
- Berichte und Portale · [DE-Bayern](https://lawinenwarndienst.bayern.de/)
- Enthält: Gefahrenstufe, Lawinenprobleme, Höhen, Exposition, Schneedecke, Tendenz
- Grenzen: CC BY 4.0; bei Ausfall oder fehlender Gültigkeit nicht als aktuell ausgeben
- Verifikation: GET_200_2026-12-29

**AINEVA_PIEMONTE – AINEVA / regionaler LWD** (P0; IT Piemont)

- Zugriff: [Öffentliches CAAMLv6 JSON](https://bollettini.aineva.it/albina_files/latest/IT-21_de_CAAMLv6.json) · [Originaldokumentation](https://bollettini.aineva.it/more/open-data)
- Enthält: Gefahrenstufen, Höhen, Expositionen, Probleme und Bulletintext
- Grenzen: AINEVA stellt Dateien je Region bereit; Rechte prüfen
- Verifikation: GET_200_2026-12-29

**AINEVA_AOSTA – AINEVA / regionaler LWD** (P0; IT Aostatal)

- Zugriff: [Öffentliches CAAMLv6 JSON](https://bollettini.aineva.it/albina_files/latest/IT-23_de_CAAMLv6.json) · [Originaldokumentation](https://bollettini.aineva.it/more/open-data)
- Enthält: Wie AINEVA Piemont
- Grenzen: Gültigkeit, Regions-ID und Rechte prüfen
- Verifikation: GET_200_2026-12-29

**AINEVA_LOMBARDIA – AINEVA / regionaler LWD** (P0; IT Lombardei)

- Zugriff: [Öffentliches CAAMLv6 JSON](https://bollettini.aineva.it/albina_files/latest/IT-25_de_CAAMLv6.json) · [Originaldokumentation](https://bollettini.aineva.it/more/open-data)
- Enthält: Wie AINEVA Piemont
- Grenzen: Gültigkeit, Regions-ID und Rechte prüfen
- Verifikation: GET_200_2026-12-29

**AINEVA_VENETO – AINEVA / regionaler LWD** (P0; IT Veneto)

- Zugriff: [Öffentliches CAAMLv6 JSON](https://bollettini.aineva.it/albina_files/latest/IT-34_de_CAAMLv6.json) · [Originaldokumentation](https://bollettini.aineva.it/more/open-data)
- Enthält: Wie AINEVA Piemont
- Grenzen: Gültigkeit, Regions-ID und Rechte prüfen
- Verifikation: GET_200_2026-12-29

**AINEVA_FVG – AINEVA / regionaler LWD** (P0; IT Friaul-Julisch Venetien)

- Zugriff: [Öffentliches CAAMLv6 JSON](https://bollettini.aineva.it/albina_files/latest/IT-36_de_CAAMLv6.json) · [Originaldokumentation](https://bollettini.aineva.it/more/open-data)
- Enthält: Wie AINEVA Piemont
- Grenzen: Gültigkeit, Regions-ID und Rechte prüfen
- Verifikation: GET_200_2026-12-29

**MF_BERA – Météo-France BERA/BRA** (P0; FR Alpen)

- Zugriff: [Kostenfreie API mit Konto; Web öffentlich](https://portail-api.meteofrance.fr/web/fr/api/DonneesPubliquesBRA) · [Originaldokumentation](https://www.data.gouv.fr/dataservices/api-bulletin-avalanche)
- Berichte und Portale · [Alpes du Nord](https://meteofrance.com/meteo-montagne/alpes-du-nord/risques-avalanche) · [Alpes du Sud](https://meteofrance.com/meteo-montagne/alpes-du-sud/risques-avalanche)
- Enthält: Massif-Bulletins als XML und PDF, Gefahrenstufen, Höhen/Exposition, Beschreibung von Schnee und Lawinen
- Grenzen: Registrierung und Berechtigungen nötig; laut Portal 100 req/min; nicht getestet; Web-Fallback MF_MONTAGNE
- Verifikation: DOKUMENTIERT

**ARSO_LWD – ARSO** (P0; SI Julische Alpen/Karawanken)

- Zugriff: [Öffentlicher HTML-Bericht](https://meteo.arso.gov.si/uploads/probase/www/avalanche/text/sl/bulletin.html) · [Originaldokumentation](https://meteo.arso.gov.si/met/sl/weather/bulletin/mountain/avalanche/bulletin/guidelines/)
- Berichte und Portale · [SI](https://meteo.arso.gov.si/met/sl/weather/bulletin/mountain/avalanche/bulletin/)
- Enthält: Lawinenstufe, kritische Hänge/Höhe/Zeit, Problem und Text
- Grenzen: Slovenisch; Ausgabe nicht zwangsläufig täglich, Datum prüfen; CAAML-API nicht verifiziert Der ältere HTML-Endpunkt verweist auf die aktuelle Seite unter bulletin_pages.SI.
- Verifikation: WEB_DOKUMENTIERT

**EAWS – European Avalanche Warning Services** (P0; Europa)

- Zugriff: [Web, Standards](https://www.avalanches.org/) · [Originaldokumentation](https://www.avalanches.org/standards/avalanche-problems/)
- Enthält: Offizielle Definitionen der Lawinenskala, Lawinenprobleme und Informationspyramide; Verweis auf nationale Dienste
- Grenzen: Keine Ersatzquelle für den gültigen regionalen Bericht; GM nicht mit EAWS-Problemen gleichsetzen
- Verifikation: WEB_DOKUMENTIERT


### Lawinenübersichten und Verzeichnisse (3)

**DAV_LAWINEN – Deutscher Alpenverein** (P2 · Alpenraum)

- [Deutscher Alpenverein](https://www.alpenverein.de/artikel/lawinenlagebericht_af4dc83e-8ff8-4845-be70-d430ae64d867)
- Verzeichnis der Lawinenwarndienste nach Ländern und Regionen.
- Nur zur Orientierung. Für die Gefahrenstufe das zuständige Originalbulletin öffnen.
- WEB_DOKUMENTIERT

**AT_LAWINEN – Lawinen.at** (P2 · AT)

- [Lawinen.at](https://lawinen.at/)
- Österreichweite Gefahrenkarte und Zugang zu den Landesdiensten.
- Warnregion, Höhe, Gültigkeit und Freitext im jeweiligen Originalbericht prüfen.
- WEB_DOKUMENTIERT

**AINEVA_BULLETINS – AINEVA** (P2 · IT Piemont, Aostatal, Lombardei, Veneto, Friaul-Julisch Venetien)

- [AINEVA](https://bollettini.aineva.it/bulletin/latest) · [Anbieter](https://aineva.it/)
- Gemeinsame Kartenansicht der regionalen Lawinenberichte.
- JavaScript kann erforderlich sein. Regionalen Bericht und Ausgabe prüfen. Gleicher Ursprung wie die jeweilige AINEVA-CAAML-Datei.
- WEB_DOKUMENTIERT

### Geodaten und Warnregionen (4)

**EAWS_REGIONS – EAWS** (P0; Europa, beteiligte Warndienste)

- Zugriff: [Geodaten-Repository](https://gitlab.com/eaws/eaws-regions) · [Originaldokumentation](https://lawinen.report/more/open-data)
- Enthält: Mikroregionspolygone und IDs für räumlichen Join
- Grenzen: CC0 laut Euregio-Doku; Version und tatsächliche Abdeckung prüfen; Grenzfälle mehrfach zuordnen
- Verifikation: DOKUMENTIERT

**SLF_REGIONS – SLF** (P0; CH)

- Zugriff: [Geometrie-API GeoJSON/KML](https://aws.slf.ch/api/warningregion/) · [Originaldokumentation](https://www.slf.ch/en/services-and-products/slf-data-service/)
- Enthält: Regionsdefinitionen und Grenzen
- Grenzen: Version der Region und Bulletinzeit zusammen speichern
- Verifikation: DOKUMENTIERT

**DEM_COPERNICUS – Copernicus DEM** (P0; Alpenraum)

- Zugriff: [Kostenloser GLO-30/GLO-90 Produktzugang](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) · [Originaldokumentation](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM)
- Enthält: Höhenraster; ableitbare Hangneigung, Exposition, Geländeprofil
- Grenzen: Digitales Oberflächenmodell, Auflösung begrenzt; kein Ersatz für amtliche hochauflösende Geländedaten, keine sichere kleinräumige Hangklassifikation
- Verifikation: DOKUMENTIERT

**OPEN_METEO_ELEVATION – Open-Meteo** (P2; Alpenraum/global)

- Zugriff: [JSON Höhen-API](https://api.open-meteo.com/v1/elevation) · [Originaldokumentation](https://open-meteo.com/en/docs/elevation-api)
- Enthält: Geländehöhe aus GLO-90 für Koordinaten
- Grenzen: 90m; nicht als steile Hangneigung/Exposition verwenden; private Quote
- Verifikation: DOKUMENTIERT


### Wetterstationen, Messwerte, Schneeprofile und Ereignisse (19)

**ALPINEMETEO – AlpineMeteo Aggregator** (P1; Alpenraum; 17 Quellregionen im V2-Snapshot)

- Zugriff: [Öffentliche Website-JSONs, keine zugesicherte API](https://alpinemeteo.com/data/station.json) · [Originaldokumentation](https://alpinemeteo.com/allstations)
- Enthält: Original-ID, Name, Höhe, Koordinaten, stationsweites lastseen; Geschwindigkeit, Böe, Luft-/Oberflächentemperatur, Schneehöhe, Schneehöhendifferenz 24h, Windrichtung, Reifindikator über separate Bulk-Feeds
- Grenzen: V2: 3104 IDs, 2703 mit mindestens einem Kartenlayer, 401 ohne; keine Messzeit pro Layer; History-Werte verschlüsselt, keine Umgehung; Betreiber und Weiterverwendung ungeklärt, sparsam/erlaubt abrufen
- Verifikation: GET_200_2026-12-29_REGISTRY; Layer_2026-12-28

**GSA_TAWES – GeoSphere Austria** (P0; AT)

- Zugriff: [Offizielle JSON-API current/historical](https://dataset.api.hub.geosphere.at/v1/station/current/tawes-v1-10min) · [Originaldokumentation](https://data.hub.geosphere.at/de/dataset/tawes-v1-10min)
- Enthält: 10min Rohdaten T, Taupunkt, Feuchte, Niederschlag, Schnee, Wind, Böe, Strahlung, Druck je nach Sensor; station_ids und parameter
- Grenzen: CC BY 4.0; ungeprüfte Rohdaten; Metadata vor Abruf; historisches TAWES-Rohfenster begrenzt
- Verifikation: GET_200_2026-12-28_V2; DOKUMENTIERT

**GSA_STATION_ARCHIVE – GeoSphere Austria** (P1; AT)

- Zugriff: [Offizielle historische API / Stationskatalog](https://dataset.api.hub.geosphere.at/v1/station/historical/tawes-v1-10min) · [Originaldokumentation](https://data.hub.geosphere.at/group/stationsdaten)
- Enthält: Roh-Historie, separate Stationsdaten-v2 Produkte mit 10min/h/d Auflösung und Qualitätsinfo
- Grenzen: Datum, verfügbare Parameter und Stationen prüfen; nicht mit archiviertem Modell verwechseln
- Verifikation: DOKUMENTIERT

**LWD_OBSERVATIONS – Lawinen.report / LWD** (P1; AT Tirol/Kärnten; IT Südtirol/Trentino; weitere AT-Dienste via deren Sites)

- Zugriff: [Öffentliche Webkarten](https://lawinen.report/) · [Originaldokumentation](https://blog.avalanche.report/at-07/2026/11/22/mit-neuen-werkzeugen-in-die-saison-2026-27/)
- Enthält: Wetterstations-Zeitverläufe, Schneeprofile, Ereignisse, Lageberichte und Beobachtungen
- Grenzen: LAWIS ab Saison 2026/27 abgelöst; Lizenz gilt je Betreiber/Datentyp, alte LAWIS-Ereignisse und fremde Messstationen ausgenommen; kein ungetesteter API-Endpunkt behaupten
- Verifikation: WEB_DOKUMENTIERT

**SLF_IMIS – WSL/SLF IMIS und manuelle Messfelder** (P0; CH)

- Zugriff: [Datenservice: CSV-Archiv und Live-API; Web-Messwerte](https://measurement-data.slf.ch/imis/stations.csv) · [Originaldokumentation](https://www.slf.ch/en/services-and-products/slf-data-service/)
- Enthält: Hochalpine Wind-/Schneestationen, Luft-/Schneedeckensensoren, manuelle HS/HN, historisch und live, SNOWPACK-Modellparameter
- Grenzen: CC BY 4.0; Live-Zugang gemäß Data Service, ggf. Registrierung; je Station Sensoren und Zeit prüfen; Schnee flach und windgeschützt gemessen
- Verifikation: DOKUMENTIERT; Stationszuordnung V2

**METEOSWISS_SMN – MeteoSwiss SwissMetNet** (P0; CH)

- Zugriff: [Offizielle CSV/STAC](https://data.geo.admin.ch/ch.meteoschweiz.ogd-smn/ogd-smn_meta_stations.csv) · [Originaldokumentation](https://opendatadocs.meteoswiss.ch/a-data-groundbased/a1-automatic-weather-stations)
- Enthält: Stammdaten, Sensorinventar, Messung T/Feuchte/Wind/Niederschlag/Strahlung/Druck, Schneefelder abhängig vom Produkt, 10min/h/d
- Grenzen: Quellenangabe; station codes und Dateninventar, ggf. separate Niederschlags- und Schneeprodukte; keine unbegrenzte Bulk-Last
- Verifikation: GET_200_2026-12-28_V2; DOKUMENTIERT

**DWD_CDC – DWD CDC** (P0; DE)

- Zugriff: [Öffentliche HTTP-Dateien / ZIP](https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/) · [Originaldokumentation](https://opendata.dwd.de/climate_environment/CDC/observations_germany/)
- Enthält: Klima-/Stationsmessungen, Temperatur, Wind, Niederschlag, tägliche Schneehöhe je Stationsprogramm; recent/historical
- Grenzen: CDC ist nicht immer live; Produktmetadaten, QC und Zeitauflösung prüfen; Stationslisten verwenden
- Verifikation: DOKUMENTIERT

**BAYERN_LWD_STATIONS – LWD Bayern** (P0; DE Bayrische Alpen)

- Zugriff: [Öffentliche Karten und Stationsseiten](https://lawinenwarndienst.bayern.de/schnee-wetter-bayern/wetter-schnee-messstationen/) · [Originaldokumentation](https://lawinenwarndienst.bayern.de/schnee-wetter-bayern/wetter-schnee-messstationen/)
- Enthält: Schneehöhe, Schneeoberflächentemperatur, Wind, Lufttemperatur, Taupunkt, Globalstrahlung
- Grenzen: Vor Abruf Stations-ID und Zeit prüfen; keine allgemeine Messwerte-API verifiziert; Rohdaten
- Verifikation: WEB_DOKUMENTIERT

**BAYERN_HND – Bayerischer Hochwassernachrichtendienst** (P1; DE Bayern)

- Zugriff: [Öffentliche Stationsseiten](https://www.hnd.bayern.de/) · [Originaldokumentation](https://www.hnd.bayern.de/schnee/isar/kranzberg-42113000)
- Enthält: Schneehöhen, Pegel, Niederschlag je Station; Beispiel Kranzberg
- Grenzen: Stationstyp und Zeit prüfen; keine garantierte automatisierte API im Audit
- Verifikation: WEB_DOKUMENTIERT_V2_AUDIT

**SOUTH_TYROL_STATIONS – Land Südtirol Wetterdienst** (P0; IT Südtirol)

- Zugriff: [Offizielle REST XML/JSON](https://api-weather.services.siag.it/api/v2/station?categoryId=3&lang=de&format=xml) · [Originaldokumentation](https://data.civis.bz.it/de/dataset/p-bz-southtyrolean-weatherservice-weatherstations/resource/3a34cbe9-32e6-48bf-9388-06db0cf799ee)
- Enthält: Bergstationen (3), Tal (1), Hydrologie (2); T, RH, Wind/Böe, HS, Sonne, Globalstrahlung je Station
- Grenzen: XML-Namen und Einheiten in aktueller Payload/Doku prüfen; missing "--"; lokale Zeit beachten
- Verifikation: GET_200_2026-12-28_V2

**TRENTINO_ARCHIVE – Meteotrentino** (P0; IT Trentino)

- Zugriff: [Offizieller Datenkatalog, Parquet/CSV](https://archivio.meteotrentino.it/share/catalog/stations.json) · [Originaldokumentation](https://www.meteotrentino.it/nuovo-archivio-dati-storici/)
- Enthält: Stationscodes, Koordinaten, Höhe, Zeitreihen je Messcode; series.json enthält Pfade und Zeiträume
- Grenzen: Rekonstruierte Lückenwerte von realen Messwerten trennen; feste Sonnenzeit UTC+1 im Archiv; CC BY 4.0 laut Summary
- Verifikation: GET_200_2026-12-28_V2

**FVG_PROTEZIONE – Protezione Civile FVG** (P0; IT Friaul)

- Zugriff: [Offizielle JSON REST API](https://monitor.protezionecivile.fvg.it/api/stations) · [Originaldokumentation](https://monitor.protezionecivile.fvg.it/api/apidocs/index.html)
- Enthält: stations, sensors, measures/latest; Wetter/Hydro, T, Wind, Regen, Schnee je Sensor
- Grenzen: Native Station/Sensor-ID verwenden; Zeit/Einheit pro Parameter; nicht alle Stationsarten relevant
- Verifikation: GET_200_2026-12-28_V2

**ARPA_PIEMONTE – ARPA Piemonte** (P0; IT Piemont)

- Zugriff: [Offizielle REST JSON](https://utility.arpa.piemonte.it/api_realtime/pie_anag) · [Originaldokumentation](https://utility.arpa.piemonte.it/api_realtime/docs)
- Enthält: Stationen/IDs, data_pie für T/RH/Wind/Regen/Schnee; pie_neve für validierte HS; historisch separate API
- Grenzen: pagination/date_from/date_to beachten; Stationstypcode kein Nachweis jedes Sensors
- Verifikation: GET_200_2026-12-28_V2

**AOSTA_DATAVIEW – Centro Funzionale Valle d’Aosta** (P0; IT Aostatal)

- Zugriff: [Web-Live + Downloadformular](https://presidi2.regione.vda.it/str_dataview) · [Originaldokumentation](https://cf.regione.vda.it/it/mappa-dati-stazioni-periferiche)
- Enthält: Stations-ID, 10min T, Schnee, Wind, Niederschlag, Hydro, Download-Formular
- Grenzen: Nicht jede Station liefert Meteorologie; automatischer Export noch nicht verifiziert; Zeit UTC beim Download
- Verifikation: WEB_DOKUMENTIERT; Einzelwerte V2_Audit

**LOMBARDIA_SENSORS – ARPA Lombardia / Regione Lombardia** (P0; IT Lombardei)

- Zugriff: [Open Data Sensorsammlung; Portal/API](https://www.dati.lombardia.it/Ambiente/Stazioni-Idro-Nivo-Meteorologiche/nf78-nj6b) · [Originaldokumentation](https://www.arpalombardia.it/temi-ambientali/meteo-e-clima/form-richiesta-dati/)
- Enthält: Sensor-ID, Station, Lage, Höhe, verfügbare Reihen T/RH/Wind/Schnee/Niederschlag
- Grenzen: Datenlink aus Katalog verwenden; E015 API ggf. Teilnahme erforderlich; aktuelle Datenlatenz und lokale Sonnenzeit prüfen
- Verifikation: DOKUMENTIERT

**VENETO_STATIONS – ARPAV** (P0; IT Veneto)

- Zugriff: [Öffentliche aktuelle Karten; historischer CSV per E-Mail](https://meteo.arpa.veneto.it/?page=dati_oggi) · [Originaldokumentation](https://www.arpa.veneto.it/dati-ambientali/dispenser-dati)
- Enthält: Wetter/Hydro/Schnee, aktuelle Stationswerte und Meteogramme, Stunden/Tagesreihen
- Grenzen: Historischer Download über Formular; kein autonomer REST-Abruf verifiziert; nicht auf E-Mail-Zugriff ohne Berechtigung zugreifen
- Verifikation: WEB_DOKUMENTIERT

**MF_OBSERVATIONS – Météo-France** (P0; FR)

- Zugriff: [API kostenfrei mit Konto](https://portail-api.meteofrance.fr/web/fr/api/DonneesPubliquesObservation) · [Originaldokumentation](https://www.data.gouv.fr/dataservices/api-donnees-dobservation)
- Enthält: Stunden-/6min-Messwerte, SYNOP, meteorologische Stationsparameter
- Grenzen: Konto/API-Schlüssel nötig; letzte 24h für Echtzeitangebot; nicht getestet
- Verifikation: DOKUMENTIERT

**MF_NIVO – Météo-France Nivo-météorologique** (P0; FR Alpen)

- Zugriff: [Öffentlich dokumentierter Datei-Download](https://donneespubliques-int.meteofrance.fr/?fond=produit&id_produit=94&id_rubrique=32) · [Originaldokumentation](https://donneespubliques-int.meteofrance.fr/?fond=produit&id_produit=94&id_rubrique=32)
- Enthält: Bergstationsdaten Wind, T, RH, Schneehöhen und Schneedeckenmerkmale; tägliche Dateien letzte 15 Tage laut Produktseite
- Grenzen: Zugangsbedingungen/aktuelle Downloads prüfen; Messnetz nicht identisch mit allen automatisch gemessenen Nivôse-Stationen
- Verifikation: DOKUMENTIERT

**ARSO_STATIONS – ARSO** (P0; SI)

- Zugriff: [Öffentlicher XML-Bulk](https://meteo.arso.gov.si/uploads/probase/www/observ/surface/text/sl/observationAms_si_latest.xml) · [Originaldokumentation](https://meteo.arso.gov.si/)
- Enthält: Aktuelle Stationen mit Koordinaten/ID/Uhrzeiten, T/Td/RH/Wind/Böen/Niederschlag, Schnee falls verfügbar
- Grenzen: Pro Sensor Feld und Einheit prüfen; ISO-ähnliche lokale Zeit und UTC unterscheiden
- Verifikation: GET_200_2026-12-29


### Numerische Prognosen, Historie und Großwetterlage (10)

**OPEN_METEO_FORECAST – Open-Meteo Modellaggregator** (P0; Alpenraum/global)

- Zugriff: [JSON API ohne Key für private nichtkommerzielle Nutzung](https://api.open-meteo.com/v1/forecast) · [Originaldokumentation](https://open-meteo.com/en/docs)
- Enthält: Standort-/Höhenbezogene Stundenprognose T, RH, Taupunkt, Niederschlag, snowfall, snow_depth, freezing_level_height, Wind/Richtung/Böe, Wolken, Strahlung und modellabhängige Zusatzfelder
- Grenzen: 10.000 gewichtete Calls/Tag laut Pricing, kein SLA; Modelle explizit dokumentieren; Schnee modelliert, Höhe repräsentativ; https://open-meteo.com/en/terms
- Verifikation: GET_200_2026-12-29_BEISPIEL

**OPEN_METEO_ENSEMBLE – Open-Meteo** (P1; Alpenraum/global)

- Zugriff: [Ensemble API](https://ensemble-api.open-meteo.com/v1/ensemble) · [Originaldokumentation](https://open-meteo.com/en/docs/ensemble-api)
- Enthält: Einzelmitglieder/Spreads für Witterungsverlauf, Niederschlag, Wind, Temperatur; Modelle unterschiedlich
- Grenzen: Nicht als unabhängige Einzelmodelle behandeln, wenn gleiche Herkunft; gewichtete Quote
- Verifikation: DOKUMENTIERT

**OPEN_METEO_HIST – Open-Meteo** (P1; Alpenraum/global)

- Zugriff: [Reanalyse JSON](https://archive-api.open-meteo.com/v1/archive) · [Originaldokumentation](https://open-meteo.com/en/docs/historical-weather-api)
- Enthält: ERA5, ERA5-Land, ggf. IFS; T, Wind, Niederschlag, Schnee etc. modelliert
- Grenzen: Kein Ersatz für Messstation; Reanalyse zeitverzögert, Modellorographie; nicht als damalige Prognose ausgeben
- Verifikation: DOKUMENTIERT

**OPEN_METEO_HIST_FORECAST – Open-Meteo** (P1; Alpenraum/global)

- Zugriff: [Archivierte Modellprognosen](https://historical-forecast-api.open-meteo.com/v1/forecast) · [Originaldokumentation](https://open-meteo.com/en/docs/historical-forecast-api)
- Enthält: Historische Forecasts mit kurzen Lead Times, zur rückwirkenden Wetteranalyse und Modellvergleich
- Grenzen: Historische Vorhersage ungleich real beobachtetes Wetter; Einzel-Läufe siehe https://open-meteo.com/en/docs/single-runs-api
- Verifikation: DOKUMENTIERT

**GSA_FORECAST – GeoSphere Austria** (P0; AT / Alpen-Adria je Modell)

- Zugriff: [Data Hub API / GRIB/NetCDF je Produkt](https://data.hub.geosphere.at/group/wettervorhersagen) · [Originaldokumentation](https://dataset.api.hub.geosphere.at/v1/docs/)
- Enthält: Hochauflösende regionale Modelle, C-LAEF AlpeAdria deterministisch und Ensemble; Temperatur, Niederschlag, Wind u.a.
- Grenzen: Produkt, Modelllauf, Vorhersagehorizont und räumliche Abdeckung auswählen; Download nicht auf gesamtes Gitter ausweiten
- Verifikation: DOKUMENTIERT

**METEOSWISS_FORECAST – MeteoSwiss** (P0; CH / angrenzende Alpen)

- Zugriff: [Offizielle STAC/GRIB + lokale Forecastdaten](https://opendatadocs.meteoswiss.ch/e-forecast-data) · [Originaldokumentation](https://opendatadocs.meteoswiss.ch/e-forecast-data/e2-e3-numerical-weather-forecasting-model)
- Enthält: ICON-CH1-EPS 1 km/33h, CH2-EPS 2,1 km/120h; lokale Vorhersagen; KENDA Analyse
- Grenzen: Modell-Run/Member und Höhenbezug speichern; Dateigrößen begrenzen; Quellennennung
- Verifikation: DOKUMENTIERT

**DWD_NWP – DWD** (P1; DE, Europa je Modell)

- Zugriff: [Offizielles HTTP Open Data GRIB2/KML](https://opendata.dwd.de/weather/nwp/) · [Originaldokumentation](https://opendata.dwd.de/weather/)
- Enthält: ICON-D2/EU/global, MOSMIX-Punktprognosen über weather/local_forecasts; T, Wind, Niederschlag, Druck etc.
- Grenzen: Variablen/Modelldomänen und Dateinamen aus Verzeichnis lesen; nicht notwendigerweise hochalpine Stationen; Modelldaten statt Messwerte
- Verifikation: DOKUMENTIERT

**ECMWF_OPEN – ECMWF** (P1; Alpenraum/global)

- Zugriff: [Offenes IFS/AIFS GRIB2-Subset](https://data.ecmwf.int/forecasts/) · [Originaldokumentation](https://www.ecmwf.int/en/forecasts/datasets/open-data)
- Enthält: Druckfelder, 500 hPa Geopotential, 850 hPa T/Wind, Niederschlag/Feuchte, je Produkt Ensemble; 0,25° bzw. IFS 0,1°
- Grenzen: CC BY 4.0; rollierendes Archiv, nicht volle ECMWF-Daten; GRIB-Teilbereiche/Parameter statt globaler Bulkdownloads
- Verifikation: DOKUMENTIERT

**ECMWF_CHARTS – ECMWF** (P0; Alpenraum/global)

- Zugriff: [Kostenfrei einsehbare Modellkarten](https://www.ecmwf.int/en/forecasts/charts) · [Originaldokumentation](https://www.ecmwf.int/en/forecasts/datasets/ensemble-mean-and-spread-500-hpa-geopotential-height)
- Enthält: Geopotential, Druck, Frontenindizien, Strömung, Ensemble-Mittel/Streuung, Temperatur/Niederschlag; Großwetterregime
- Grenzen: Nicht jede Chart offen; aktuelle Runzeit beachten; Modellkarten nicht als Messungen behandeln
- Verifikation: WEB_DOKUMENTIERT

**WETTERZENTRALE – Wetterzentrale** (P2; Europa)

- Zugriff: [Öffentliche Modellkarten](https://wetterzentrale.de/de/topkarten.php?map=3&model=gfs) · [Originaldokumentation](https://wetterzentrale.de/de/default.php?clan=de)
- Enthält: GFS/ECMWF/ICON Karten, Geopotential 500 hPa, Druck, 850 hPa Wind/T, Niederschlag
- Grenzen: Sekundärer Visualisierer; nicht zusätzliche unabhängige Quelle; keine API/Redistribution annehmen
- Verifikation: WEB_DOKUMENTIERT


### Regionale Bergwetterberichte (12)

**DAV_BERGWETTER – Deutscher Alpenverein** (P0 · Gesamter Alpenraum)

- [Wetterlage und Alpenbericht](https://www.alpenverein.de/bergwetter/alpen) · [Gebietsauswahl](https://www.alpenverein.de/bergwetter) · [Erläuterungen zu den Kennwerten](https://www.alpenverein.de/artikel/bergwetter-infos-zu-den-regionsprognosen_226b6833-44cb-4aa6-942c-957e585a20fe)
- Wetterdienst · GeoSphere Austria, Regionalstelle Innsbruck
- Gesamtalpenlage, Ost- und Westalpenberichte, Trend und Prognosezuverlässigkeit. Regionale 6-Stunden-Tabellen mit Temperatur nach Höhe, Sonne, Nebel, Niederschlag, Neuschnee, Schneefall- und Frostgrenze, Wind, Böen und Gewitterrisiko.
- Ausgabezeit und Zieldatum je Abschnitt prüfen. Maßstab aus der Überschrift übernehmen. Ein Ost- oder Westalpentrend auf einer Regionsseite gilt für den Großraum. Regionale Prognosewerte sind keine Stationsmessungen. DAV und GeoSphere bei identischer Ausgabe als eine Quelle behandeln. Keine offene API verifiziert. Die redaktionelle Prognose ist kein unabhängiger Modelllauf.
- [Bodenanalyse](https://deav-bergwetter-as-prod.azurewebsites.net/static/bodenanalyse_1024px.png) · Originalkarte von GeoSphere Austria mit Fronten und Isobaren. Analysezeit in UTC aus der Bildlegende ablesen. Bei Einbindung vollständiges Bild mit Zeitstempel und Urheberangabe belassen. Die Karte zeigt die Lage zum angegebenen Zeitpunkt. Vor einer Weitergabe die Nutzungsrechte prüfen.
- PDF · [Ostalpen](https://deav-bergwetter-as-prod.azurewebsites.net/static/avwetter_OSTALPEN.pdf) · [Westalpen](https://deav-bergwetter-as-prod.azurewebsites.net/static/avwetter_WESTALPEN.pdf)
- WEB_DOKUMENTIERT

*Regionalberichte*

- [Allgäuer und Bayerische Alpen West, Österreich Nord](https://www.alpenverein.de/bergwetter/alpen/allgauer-und-bayerische-alpen-west-osterreich-nord)
- [Bayerische Alpen Ost, Österreich Nord](https://www.alpenverein.de/bergwetter/alpen/bayerische-alpen-ost-osterreich-nord)
- [Bündner und Ötztaler Alpen Nord, Silvretta, Stubaier Alpen](https://www.alpenverein.de/bergwetter/alpen/bundner-und-otztaler-alpen-nord-silvretta-stubaier-alpen)
- [Zillertaler Alpen, Hohe Tauern](https://www.alpenverein.de/bergwetter/alpen/zillertaler-alpen-hohe-tauern)
- [Dolomiten Nord, Sarntaler Alpen](https://www.alpenverein.de/bergwetter/alpen/dolomiten-nord-sarntaler-alpen)
- [Ötztaler Alpen Süd, Ortler, Livigno-Alpen](https://www.alpenverein.de/bergwetter/alpen/otztaler-alpen-sud-ortler-livigno-alpen)
- [Gardasee, Dolomiten Süd, Bergamasker Alpen](https://www.alpenverein.de/bergwetter/alpen/gardasee-dolomiten-sud-bergamasker-alpen)
- [Berner Alpen, Glarner Alpen, Schweizer Voralpen](https://www.alpenverein.de/bergwetter/alpen/berner-alpen-glarner-alpen-schweizer-voralpen)
- [Aosta, Walliser Alpen, Tessin](https://www.alpenverein.de/bergwetter/alpen/aosta-walliser-alpen-tessin)
- [Karnische und Julische Alpen, Karawanken](https://www.alpenverein.de/bergwetter/alpen/karnische-und-julische-alpen-karawanken)
- [Niedere Tauern, Nockberge](https://www.alpenverein.de/bergwetter/alpen/niedere-tauern-nockberge)
- [Pyhrn bis Wienerwald](https://www.alpenverein.de/bergwetter/alpen/pyhrn-bis-wienerwald)
- [Mont-Blanc-Massiv, Savoyen](https://www.alpenverein.de/bergwetter/alpen/mont-blanc-massiv-savoyen)
- [Italienische Seealpen, Ligurische und Cottische Alpen](https://www.alpenverein.de/bergwetter/alpen/italienische-seealpen-ligurische-und-cottische-alpen)
- [Dauphiné, Vanoise](https://www.alpenverein.de/bergwetter/alpen/dauphine-vanoise)
- [Französische Seealpen, Provenzialische Alpen](https://www.alpenverein.de/bergwetter/alpen/franzosische-seealpen-provenzialische-alpen)
- [Steirisches Randgebirge, Kärntnerisch-Slowenische Alpen](https://www.alpenverein.de/bergwetter/alpen/steirisches-randgebirge-karntnerisch-slowenische-alpen)

**OeAV_BERGWETTER – Österreichischer Alpenverein** (P0; Alpenraum)

- Zugriff: [Öffentlicher Regionsbericht und Links](https://www.alpenverein.at/portal/wetter/wetterlage.php) · [Originaldokumentation](https://www.alpenverein.at/portal/wetter/wetterlage.php)
- Enthält: Gebietsspezifische Bergwetterberichte, Regionen AU/DE/CH/IT/FR/SI; Gewitter, Wind, Wetterlage
- Grenzen: Ähnlicher Ursprung wie DAV möglich; nicht als unabhängige Evidenz doppelt zählen
- Verifikation: WEB_DOKUMENTIERT

**GSA_BERGWETTER – GeoSphere Austria** (P0; AT)

- Zugriff: [Öffentliche amtliche Textprognosen](https://www.geosphere.at/de) · [Originaldokumentation](https://www.geosphere.at/de/ueber-uns/faq)
- Enthält: Bergwetter der Bundesländer über Startseite; lokale Fronten, Wind, Temperatur, Wolken
- Grenzen: Bundesland wählen, Prognosezeit und Gültigkeit beachten
- Verifikation: WEB_DOKUMENTIERT

**MF_MONTAGNE – Météo-France** (P0; FR Alpen)

- Zugriff: [Öffentlicher Bergwetter-/Schneeportal](https://meteofrance.com/meteo-montagne) · [Originaldokumentation](https://meteofrance.com/meteo-montagne)
- Enthält: Massif/Ort, Wetter, Schneelage, Messwerte, BERA-Verweise
- Grenzen: Französisch, Massif korrekt wählen; keine offene API für diese Webansicht behaupten
- Verifikation: WEB_DOKUMENTIERT

**SOUTH_TYROL_FORECAST – Land Südtirol** (P0; IT Südtirol)

- Zugriff: [Öffentlicher Wetterdienst + Open-Data-Katalog](https://wetter.provinz.bz.it/) · [Originaldokumentation](https://data.civis.bz.it/de/dataset/southtyrolean-weatherservice-weathersouthtyrol)
- Enthält: Aktuelle Wetterlage, Wochenprognose, Bergwetter, regionale Höhenparameter im Bericht
- Grenzen: Direkten Prognoseendpunkt dem offiziellen Katalog entnehmen; nicht ungetestet behaupten
- Verifikation: DOKUMENTIERT

**TRENTINO_WEATHER – Meteotrentino** (P0; IT Trentino)

- Zugriff: [Öffentliche Wetter-/Bergberichte und Datenportal](https://www.meteotrentino.it/) · [Originaldokumentation](https://www.meteotrentino.it/)
- Enthält: Regionale Wetterentwicklung, Temperaturen, Wind, Niederschlag, Schneelage je Produkt
- Grenzen: Veröffentlichung/Zeitzone beachten; kein geprüfter direkter Forecast-Endpunkt
- Verifikation: WEB_DOKUMENTIERT

**ARSO_MOUNTAIN – ARSO** (P0; SI)

- Zugriff: [Öffentlicher Bergwetterbericht](https://meteo.arso.gov.si/uploads/probase/www/sproduct/gore/sl/?lang=en&reg=julijci) · [Originaldokumentation](https://meteo.arso.gov.si/)
- Enthält: Gebirgsprognosen z.B. Julische Alpen, Bewölkung, Wind, Temperatur 1500/2500 m, Wetterentwicklung
- Grenzen: Slowenische Inhalte möglich; Region und Gültigkeit prüfen
- Verifikation: WEB_DOKUMENTIERT

**VENETO_BERGWETTER – ARPAV** (P0; IT Dolomiten/Veneto)

- Zugriff: [Öffentlicher Dolomiten-Bergwetterbericht](https://www.arpa.veneto.it/dati-ambientali/bollettini/meteo/dolomiti) · [Originaldokumentation](https://meteo.arpa.veneto.it/?lang=en&page=DM)
- Enthält: Synoptische Entwicklung, Schnee-/Nullgradgrenze, Wind und lokale Prognosen
- Grenzen: Region und Ausgabedatum beachten
- Verifikation: WEB_DOKUMENTIERT

**LOMBARDIA_WEATHER – ARPA Lombardia** (P0; IT Lombardei)

- Zugriff: [Öffentlicher Textbericht](https://www.arpalombardia.it/temi-ambientali/meteo-e-clima/bollettini-meteorologici/meteo-lombardia) · [Originaldokumentation](https://www.arpalombardia.it/temi-ambientali/meteo-e-clima/bollettini-meteorologici/meteo-lombardia)
- Enthält: Regionale Wetterentwicklung, Niederschlag, Schneefallgrenze, Wind
- Grenzen: Gebietsspezifische Aussagekraft prüfen; bei Bedarf Punktmodell
- Verifikation: WEB_DOKUMENTIERT

**AOSTA_HIGH_MOUNTAIN – Centro Funzionale Valle d’Aosta** (P0; IT Aostatal / Mont Blanc, Monte Rosa)

- Zugriff: [Öffentlicher Hochgebirgsbericht](https://cf.regione.vda.it/it/meteo-alta-montagna) · [Originaldokumentation](https://cf.regione.vda.it/it/)
- Enthält: T und Wind für 3000/4000/5000m, vier Gebirgsseiten, Vor-/Nachmittag, allgemeine Wetterprognose
- Grenzen: Automatisch modelliert; kein Hangzustand; Ausgabedatum prüfen
- Verifikation: WEB_DOKUMENTIERT

**PIEMONTE_WEATHER – Regione Piemonte / ARPA** (P0; IT Piemont)

- Zugriff: [Öffentlicher Wetterbericht](https://www.regione.piemonte.it/web/meteo) · [Originaldokumentation](https://www.regione.piemonte.it/web/meteo)
- Enthält: Synoptische Entwicklung, Temperatur, Niederschlag, Schneefallgrenze
- Grenzen: Großwetter als Kontext; Hochlagen separat mit passendem Modell
- Verifikation: WEB_DOKUMENTIERT

**FVG_MOUNTAIN – ARPA FVG / OSMER** (P0; IT Friaul)

- Zugriff: [Öffentlicher Bergwetterbericht](https://www.meteo.fvg.it/monti.php?ln=&m=0) · [Originaldokumentation](https://www.meteo.fvg.it/monti.php?ln=&m=0)
- Enthält: Wetterlage, Temperatur 2000m, Wind 3000m, Niederschlagswahrscheinlichkeit, Schneefallgrenze
- Grenzen: Nicht jede Prognose auf Tourenhöhe; Datum und Gebirgssektor prüfen
- Verifikation: WEB_DOKUMENTIERT


### Schneekarten und Schneehistorie (4)

**GSA_SNOWGRID – GeoSphere Austria SNOWGRID-CL** (P0; AT)

- Zugriff: [Offizielles Raster / API über Datenkatalog](https://data.hub.geosphere.at/dataset/snowgrid_cl-v2-1d-1km) · [Originaldokumentation](https://data.hub.geosphere.at/dataset/snowgrid_cl-v2-1d-1km)
- Enthält: Schneehöhe und Schneewasseräquivalent (SWE) auf 1km Raster, tägliche Klimaanalyse
- Grenzen: Tagesanalyse, nicht Echtzeit oder verifizierte Prognose; Produktlatenz prüfen; keine Hangschneehöhe
- Verifikation: DOKUMENTIERT

**SLF_SNOWMAPS – SLF / OSHD** (P0; CH)

- Zugriff: [Öffentliche Schneekarten](https://www.slf.ch/de/services-und-produkte/schneekarten/) · [Originaldokumentation](https://www.slf.ch/de/lawinenbulletin-und-schneesituation/schneekarten/details-zu-schneehoehe/)
- Enthält: Schneehöhe, Neuschnee 24/48/72h, relative Schneehöhe und modellierte Verteilung; ICON+Messungen
- Grenzen: Nicht dasselbe wie Sensorwert; Modellauflösung/Zeitraum prüfen, keine allgemeine offene Karten-API hier verifiziert
- Verifikation: WEB_DOKUMENTIERT

**COPERNICUS_FSC – Copernicus CLMS** (P1; Europa)

- Zugriff: [Download/STAC/Sentinel Hub nach Produktbedingungen](https://land.copernicus.eu/en/products/snow/fractional-snow-cover) · [Originaldokumentation](https://documentation.dataspace.copernicus.eu/Data/CopernicusServices/CLMS.html)
- Enthält: Optisch beobachteter Schneebedeckungsanteil (20m), Qualitätsmasken, wolkenabhängige Wiederholung
- Grenzen: Kein HS-Wert, keine Schneestabilität; Aufnahmedatum, Wolken und Schatten auswerten; ggf. kostenloses Konto/Quoten
- Verifikation: DOKUMENTIERT

**ERA5_LAND – Copernicus CDS / ECMWF** (P1; Alpenraum/global)

- Zugriff: [Kostenlos mit Konto/Datensatzbedingungen, CDS API](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-land?tab=download) · [Originaldokumentation](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-land-timeseries?tab=download)
- Enthält: Historische T, Strahlung, Schnee, Schneeschmelze, SWE, Niederschlag, Boden/Schneeschichttemperatur
- Grenzen: Reanalyse, grobes Raster, Latenz, Einheiten (SWE vs physische Tiefe) prüfen; für aktuelle Hangbedingungen kein Ersatz
- Verifikation: DOKUMENTIERT


### Nowcast, Radar, Satellit und Wetterwarnungen (5)

**GSA_INCA – GeoSphere Austria** (P0; AT)

- Zugriff: [Offizielle Dataset API](https://data.hub.geosphere.at/de/dataset/nowcast-v1-15min-1km) · [Originaldokumentation](https://data.hub.geosphere.at/group/wettervorhersagen)
- Enthält: INCA Kurzfristprognose 1km/15min, bis 3h; weitere INCA Analyseprodukte im Hub
- Grenzen: Nicht mit Stationsmessung gleichsetzen; Raster und Zeit beachten; nur relevante Ausschnitte
- Verifikation: DOKUMENTIERT

**EUMETSAT_VIEW – EUMETSAT** (P1; Europa)

- Zugriff: [Öffentliche Satellitenbild-Webkarte](https://view.eumetsat.int/) · [Originaldokumentation](https://view.eumetsat.int/)
- Enthält: Wolkenfelder, Nebel, Schnee/Fog RGB, Fronten und zeitliche Animationen
- Grenzen: Bildzeit beachten; Wolken-/Schneeinterpretation nicht automatisch sicher; keine Wetterstation
- Verifikation: WEB_DOKUMENTIERT

**DWD_RADOLAN – DWD** (P1; DE und Radar-Randbereich)

- Zugriff: [Öffentliche Radar-Dateien](https://opendata.dwd.de/weather/radar/radolan/) · [Originaldokumentation](https://opendata.dwd.de/weather/radar/)
- Enthält: Radarniederschlag und Summen je Produkt, Intensität und zeitlicher Verlauf
- Grenzen: Radarabschattung in den Bergen, Schnee-/Mischphase und Bodenniederschlag unsicher; keine HS
- Verifikation: DOKUMENTIERT

**METEOALARM – EUMETNET / MeteoAlarm** (P0; Europa)

- Zugriff: [Öffentliches Warnportal, API kostenlos mit Key über MeteoGate](https://api.meteogate.eu/warnings/) · [Originaldokumentation](https://api.meteoalarm.org/)
- Enthält: CAP/GeoJSON amtliche Warnungen (Sturm, Schnee/Eis, Starkregen, Gewitter etc.), Gültigkeit und Gebiet
- Grenzen: Nicht Ersatz für LWD-Bulletin; Key/Quoten prüfen, offizielle Warntexte und Zeit erhalten
- Verifikation: DOKUMENTIERT

**METEOSWISS_RADAR – MeteoSwiss** (P1; CH)

- Zugriff: [Offizielle Radar-Daten im Open-Data-Katalog](https://opendatadocs.meteoswiss.ch/) · [Originaldokumentation](https://opendatadocs.meteoswiss.ch/general/faq)
- Enthält: Niederschlagsradar und Hagelradar, Produktkatalog D
- Grenzen: Aktuelle Produktbeschreibung und Downloadpfade prüfen; Radar nicht gleich Schnee am Boden
- Verifikation: DOKUMENTIERT


### Webcams, Begehungsberichte und Vergleich (5)

**PANOMAX – Panomax / jeweilige Betreiber** (P1; Alpenraum)

- Zugriff: [Öffentliche Webcamkarte](https://www.panomax.com/de) · [Originaldokumentation](https://www.panomax.com/de)
- Enthält: Panoramen, Schneegrenze, Sichtbarkeit, Wolken, Fels-/Schneebedeckung und ggf. Archiv
- Grenzen: Aufnahmezeit, Blickrichtung, Höhe und Sicht prüfen; keine flächige Aussage, keine Streaming-Massenabfragen oder Rechte zur Bildweitergabe annehmen
- Verifikation: WEB_DOKUMENTIERT

**FERATEL – Feratel / jeweilige Betreiber** (P1; Alpenraum)

- Zugriff: [Öffentliche Webcamkarte](https://www.feratel.com/en/webcams) · [Originaldokumentation](https://www.feratel.com/en/webcams)
- Enthält: Aktuelle Panoramen, Sicht, Schnee, Zustand der sichtbaren Umgebung
- Grenzen: Nicht aus präparierter Piste auf Wildgelände schließen; Bildzeit und Rechte prüfen
- Verifikation: WEB_DOKUMENTIERT

**GIPFELBUCH – Gipfelbuch.ch** (P1; CH und Alpenraum)

- Zugriff: [Öffentliche Verhältniseinträge](https://www.gipfelbuch.ch/) · [Originaldokumentation](https://www.gipfelbuch.ch/outdoornews/885-tourenplanung-auf-gipfelbuchch-informationen-zu-wetter-lawinensituation-und-schneehoehen)
- Enthält: Datierten Tourenberichte, Auf-/Abstieg, Schnee-/Eis-/Felszustand, ggf. Bilder
- Grenzen: Autor/Begehungs- statt Veröffentlichungsdatum, genaue Route, Höhe, Wetteränderung; keine amtliche Beurteilung
- Verifikation: WEB_DOKUMENTIERT

**CAMPTocamp – Camptocamp** (P1; Alpenraum, insbesondere FR/CH/IT)

- Zugriff: [Öffentliche Tourenberichte; JSON API als Kandidat](https://www.camptocamp.org/) · [Originaldokumentation](https://forum.camptocamp.org/t/export-flux-des-sorties/251854)
- Enthält: Outings / Conditions, Datum, Aktivität, Beschreibung, Route; API https://api.camptocamp.org/outings
- Grenzen: API-Filter, Rechte und Limits vor Einsatz überprüfen; Communityberichte nicht verallgemeinern
- Verifikation: DOKUMENTIERT_VIA_PROJEKTFORUM; API NICHT_GETESTET

**SKITOURENGURU – Skitourenguru** (P2; Alpenraum)

- Zugriff: [Öffentliche Webanwendung mit Nutzungsbedingungen](https://www.skitourenguru.com/) · [Originaldokumentation](https://wiki.skitourenguru.com/de/articles/a0027.html)
- Enthält: Routenbezogene modellierte Risikoindikatoren aus amtlichem Bulletin und Terrain
- Grenzen: Nicht Wetter- oder Schneemessung; keine unabhängige Sicherheitsevidenz; Nutzungsbedingungen und Zugriff beachten
- Verifikation: WEB_DOKUMENTIERT

### Lawinengelände und DAV-Methoden (7)

Die regionale Zuordnung benennt mögliche Quellen. Nur bei Lawinenbezug und tatsächlicher örtlicher Abdeckung verwenden. [Kartenprüfung](../knowledge/avalanche/terrain_layers.md) und [technische Angaben](../knowledge/avalanche/terrain_sources.json) unterscheiden Kartenlink, Kachelzugriff und konkreten Befund.

**SKG_ATHM – Skitourenguru** (P1 · Alpenraum nach Abdeckung)

- [Zugang über Kartenmenü Lawinengelände (ATHM)](https://www.skitourenguru.com/) · [Dokumentation](https://wiki.skitourenguru.com/de/articles/a0029.html)
- Statisches Potenzial für Auslösung durch Wintersportler im Umfeld
- Keine Schneestabilität oder spontane Aktivität. Abdeckung und Legende bestätigen.
- WEB_DOKUMENTIERT

**SKG_ATHM_OFFLINE – Skitourenguru** (P1 · Alpenraum nach Ausschnitt)

- [Zugang über Kartenpakete unter 3.4](https://wiki.skitourenguru.com/de/articles/a0017.html) · [Dokumentation](https://wiki.skitourenguru.com/de/articles/a0029.html)
- Offlineoption für denselben ATHM-Layer
- Private nichtkommerzielle Nutzung nach Anbieter- und Rohdatenbedingungen. Verfügbarkeit einzelner Pakete offen.
- WEB_DOKUMENTIERT

**SLF_CAT – SLF / White Risk** (P1 · Schweizer Alpen nach Abdeckung)

- [Zugang über Offizieller Kartenverweis](https://map.geo.admin.ch/?E=2683853.91&N=1162342.91&bgLayer=ch.swisstopo.pixelkarte-farbe&lang=de&layers=WMTS%7C%7Cch.slf.terrainclassification-hybr%7C%7Chttps%3A%2F%2Fmap.slf.ch%2FWMTSCapabilities.public.xml%2CWMTS%7C%7Cch.slf.terrainclassification-hom%7C%7Chttps%3A%2F%2Fmap.slf.ch%2FWMTSCapabilities.public.xml%2Cch.swisstopo.hangneigung-ueber_30%2Cch.swisstopo-karto.skitouren%2Cch.swisstopo-karto.schneeschuhrouten%2Cch.bafu.wrz-wildruhezonen_portal&layers_opacity=1%2C1%2C0.4%2C1%2C0.8%2C0.8&layers_visibility=true%2Cfalse%2Cfalse%2Cfalse%2Cfalse%2Cfalse&topic=ech&zoom=6) · [Dokumentation](https://content.whiterisk.ch/help/kartenmaterial/classified-avalanche-terrain-cat)
- Anriss, Fernauslösung und modellierter Auslauf
- Szenarien bis Größe 3. Kartenlink ermittelt, Kacheln ungeprüft.
- WEB_DOKUMENTIERT

**SLF_ATH – SLF / White Risk** (P1 · Schweizer Alpen nach Abdeckung)

- [Zugang über Offizieller Kartenverweis](https://map.geo.admin.ch/?E=2683853.91&N=1162342.91&bgLayer=ch.swisstopo.pixelkarte-farbe&lang=de&layers=WMTS%7C%7Cch.slf.terrainclassification-hybr%7C%7Chttps%3A%2F%2Fmap.slf.ch%2FWMTSCapabilities.public.xml%2CWMTS%7C%7Cch.slf.terrainclassification-hom%7C%7Chttps%3A%2F%2Fmap.slf.ch%2FWMTSCapabilities.public.xml%2Cch.swisstopo.hangneigung-ueber_30%2Cch.swisstopo-karto.skitouren%2Cch.swisstopo-karto.schneeschuhrouten%2Cch.bafu.wrz-wildruhezonen_portal&layers_opacity=1%2C1%2C0.4%2C1%2C0.8%2C0.8&layers_visibility=false%2Ctrue%2Cfalse%2Cfalse%2Cfalse%2Cfalse&topic=ech&zoom=6) · [Dokumentation](https://content.whiterisk.ch/help/kartenmaterial/avalanche-terrain-map-atm)
- Kontinuierlicher Gefahrenhinweis mit Folgen
- Szenarien bis Größe 3. Keine Trennung von Anriss und Auslauf. Kacheln ungeprüft.
- WEB_DOKUMENTIERT

**DAV_MANTRA – DAV** (P1 · DAV)

- [Zugang über Lehrseite](https://www.alpenverein.de/verband/bergsport/bildung/publikationen/alpin-lehrplan-4/lawinenmantra) · [Dokumentation](https://www.alpenverein.de/artikel/lawinen-risikomanagement-2027_c8509627-20ab-44e4-bbab-c24a3efdaff5)
- Fünf Prüfschritte, GKMR+M und Faktor Mensch
- Lehrrahmen. Aktuelle Lage gesondert beschaffen.
- WEB_DOKUMENTIERT

**DAV_SNOWCARD – DAV** (P1 · DAV)

- [Zugang über Anwendungshinweise](https://www.alpenverein.de/artikel/3-fragen-zum-risikocheck-mit-der-snowcard_72eba809-63ae-4d59-94fa-e364d970bc38) · [Dokumentation](https://www.alpenverein.de/artikel/dav-snowcard-lawinen-risiko-check_cb31e9b1-50be-4c42-ad39-7452f9d98c74)
- Zuordnung des Beurteilungsbereichs, Steilheit und Kernzone
- Farbe nur aus Originalgrafik. Einzugsraum separat prüfen.
- WEB_DOKUMENTIERT

**DAV_LAWINENCHECK – DAV** (P1 · DAV)

- [Zugang über PDF der öffentlichen Checkliste](https://www.alpenverein.de/files/2312-lawinen-checkliste_ol.pdf) · [Dokumentation](https://ausbildung.alpenverein.de/coursedetails.aspx?cnmd=S01045&courseno=2026-B316&id=10001013)
- Problembezogene Einzugsräume und Entscheidungsstruktur
- Die Kursbeschreibung nennt den Analyser. Die Checkliste ist kein Beleg für dessen vollständige Detailfassung.
- WEB_DOKUMENTIERT

## Abgrenzung
Die Quelle muss für jede konkrete Tour erneut aktuell abgerufen werden. Der Katalog ist nicht vollständig für jedes lokale oder private Messnetz; vor Implementierung nicht getestete Schnittstellen verifizieren. Es wurde keine Software integriert und kein weiterer 401er-Einzelaudit durchgeführt.

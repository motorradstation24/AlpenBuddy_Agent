# Datenbedarf nach Prozess und öffentlichem Angebot

**Zusatz für Lawinenexposition** · [Layerdaten](../avalanche/terrain_sources.json) mit der [Prüfung je Schlüsselstelle](../avalanche/dav_lawinenmantra.md) verbinden. Für Aufstieg und Rückweg je Zeitfenster die Herkunft der Daten und die räumliche Passung getrennt dokumentieren.

## Wie die Matrix zu lesen ist

**D · Fachliche Auslegung** Die Zeitangaben sind Zielgrößen für die Unterscheidbarkeit von Ereignissen. Sie sind weder universelle Mindestfrequenzen noch Garantien. Wenn nur Tageswerte vorliegen, bleiben kurzzeitige Umkehrungen offen. Ein Prozess mit mehreren plausiblen Zeitmaßstäben benötigt die feinste relevante Folge und den historischen Rahmen. Die räumliche Einheit richtet sich nach der Frage. Ein feines Raster erzeugt keine zusätzlichen Messungen.

**Bezugsrahmen** · Der Auftrag nennt als mögliche Basis Stationswerte, Wettermodelle einschließlich älterer Prognosen, Lufttemperaturen, Schneehaut, Schneehöhe, Niederschlag, Wind, Feuchte, Taupunkt, Strahlung, Wolken, Nullgradgrenze, Wetterlagen und amtliche Berichte. Die Spalte „Basis“ bezeichnet verwendbare Arten solcher Informationen. Sie sagt nichts über eine bestimmte Installation, Sensorvollständigkeit oder tatsächlich vorhandene Zeitreihen aus. „Zusatz“ bezeichnet unabhängig davon nötige Präzisierungen. Ortsbefunde und Tourenberichte sind eigenständige Beobachtungen.

## Physikalische Anforderungsmatrix

| Prozess | Basis | Zielauflösung und Historie | Raum und Zusatz, hilfreicher Sensor | Ersatz und verbleibende Grenze | Bezug |
|---|---|---|---|---|---|
| Niederschlag und Phase | Niederschlag, Tₐ, Feuchte, Nullgradgrenze | 10–60 min, gesamtes Ereignis mit Vorlauf | Tal–Mittel–Kamm, Phasensensor, beheizter Wägegeber, Vertikalprofil | Feuchttemperatur und Sichtmeldung, Windverlust und Schmelzschicht offen | I1 G8 J6 |
| Kristallform und Graupel | Wetterlage und Verlauf | Je Schauer und Wechsel im Sturm | Wolkenweg, Sichtbefund, Lupe oder Partikelbild | Konvektion als Verdacht, Gestalt am Boden unbestimmt | H8 F14 |
| Masse, Dichte, Porenraum | HS und Niederschlag | Stündlich bis täglich, ab Schichtbildung | Ungestörtes Feld, Schneekissen oder Dichteprofil, SWE, HN-Brett | Dichte über Wasser und Dicke derselben Lage, ohne Massenbilanz offen | P1 F13 D1 |
| Setzung und Sinterung | HS, Tₐ, Tₛ | Stunden, erste Tage und Folgelasten | Wiederholte Schichtmarken, Härte, Dichte und Temperatur | Ruhige HS-Abnahme zeigt keine Bindungsfestigkeit | D9 F9 |
| Leitung und Kälteinhalt | Tₛ und HS | 10–60 min, Tage bis Saison | Thermistorkette mit Lagebezug, Bodensonde und Schichtdichte | Gesamtgradient grob, innere Extremwerte unbekannt | D8 G10 J7 |
| Tiefenreif | HS, Frostverlauf | Tagesgang und Historie ab erstem Schnee | Schneearme und -reiche Vergleichsstellen, Basistemperatur und Kornprobe | Dünne frühe Bedeckung plus Kälte, heutige Kontinuität ungeklärt | C15 I6 |
| Oberflächennahe Kantung | Tₛ, Sonne und Wind | 10–30 min, mehrere Tag-Nacht-Zyklen | Temperatur in obersten Zentimetern und Kornbild auf verschiedenen Aspekten | Differenz Tₐ–Tₛ ersetzt keinen inneren Gradienten | A7 P3 |
| Oberflächenreif | Tₛ, Feuchte, Wind, Bewölkung | 10–30 min ab Abend bis Überdeckung | Lichtung, Mulde, Kamm, Reifpunkt, Kontaktfoto, Strahlungsbilanz | Bildungspotenzial, Zerstörung und spätere Ausdehnung offen | K3 C13 |
| Kurzwellige Absorption | Strahlung und Wolken | 10–30 min, voller Tageslauf, Vorzustand | Hanghorizont, Datum, Direkt- und Diffusanteil, Albedometer | Globalstrahlung plus Geometrie, Reflexion und Albedo unsicher | P2 K1 |
| Langwellige Abkühlung | Wolken, Tₐ, Tₛ | 10–30 min, Dämmerung bis Morgen, mehrere Nächte | Pyrgeometer auf- und abwärts, Wolkenbasis, freie Himmelssicht | Nächtliche Hautabkühlung, Gegenstrahlung und Gefrieranteil uneindeutig | P2 C10 |
| Turbulenz und Föhn | Wind, Feuchte, Taupunkt, Tₐ und Tₛ | 10–30 min und Böen, gesamte Phase | Freie Flanke und geschützte Mulde, Messhöhe, Druck, Rauigkeit | Vorzeichen aus Temperatur- und Feuchtegefälle, Betrag offen | H1 P2 |
| Inversion | Tₐ mehrerer Höhen, Wolken | 10–60 min, vor und nach Windwechsel | Synchrone Höhenstaffel, Feuchte, Sicht und Nebelobergrenze | Modellprofil, lokale Entkopplung offen | G8 H1 |
| Verfrachtung | Windrichtung, Mittel, HN-Indiz, HS | 10–30 min plus Böen, ab letzter lockerer Auflage | Freier Windmast, geschütztes Feld, Lee und Luv, Driftbeobachtung | Schneefahnen und gegensätzliche HS-Verläufe, Ablagerungstiefe offen | D2 D11 D10 |
| Regenlast und Schmelze | Niederschlag, Taupunkt, Strahlung | 10–60 min, seit letzter kalter Phase | Phasenbeobachtung je Höhe, SWE und Energiebilanz | Abfluss und HS, Anteil von Setzung und Infiltration unklar | B1 P2 |
| Wasserwege und Stau | Tₛ, Niederschlag, HS | Stündliche Folge, mehrere Tage und Krustenchronik | Mehrere benachbarte Feuchteprofile, dielektrische Sonde, Lysimeter | Einsinken und Abfluss zeigen Folgen, kein räumlicher Tiefenbefund | D7 F5 |
| Wiedergefrieren | Tₛ, Wind, Feuchte, Strahlung | 10–30 min seit letzter Benetzung | Temperatur und Feuchte in mehreren Tiefen, Deckeldicke und Unterstützung | Hautfrost, Tragfähigkeit offen | D18 H3 |
| Auffirnen | Tagesbilanz, Tₛ, Wolken | 10–30 min, aktuelle Nacht und mehrere Zyklen | Teilhang und Rückweg, Horizont, Kornform und sichere Belastungsbeobachtung | Relative Reihenfolge statt Uhrzeit, kein Nachweis der Unterlage | F10 C10 |
| Brett und Bruch | Bulletin, Wetterchronik | Ereignisbezogen und bei Lastwechsel, saisonal | Vergleichbare Profile mit Bruchlage, ECT, RB oder PST und dokumentierte Aktivität | Wetter- und Schichtverdacht, kein Ersatz für lokale Mechanik | F7 K8 B18 |
| Gleiten | Wetter, HS, Bulletin | Rissänderungen und saisonale Vorgeschichte | Ganze Bahn, Bodenkontakt, Untergrund, wiederholte Bilder | Altes Inventar oder Riss belegt keinen Auslösezeitpunkt | E1 B7 |
| Schneekontinuität | HS und Schneefall | Nach jeder wesentlichen Änderung, letzte brauchbare Aufnahme | Teilstrecke, datierte Webcam, schneefreies Vergleichsbild und Satellit | Sichtbare Fläche ohne Tiefen- oder Brückennachweis | C5 F13 |
| Einzugsraum und Folgen | Bulletin, Ortsbezug | Reliefstand plus aktuelle Änderungen, Ereignisgeschichte | Meterrelief, Wald, Auslauf, Gegenhang und Barrieren | Karte und historischer Auslauf, seltene Reichweite unbekannt | C6 J1 K1 C18 |
| Warn- und Modellgültigkeit | Läufe und Bulletinversionen | Jede Ausgabe, Korrektur und Gültigkeit | Pro Warneinheit, Teilhang und Vorhersagezeit | Neuester Bericht erklärt nicht automatisch frühere Kenntnis | C12 J4 C7 K10 |

## Was öffentlich nachvollziehbar verfügbar ist

**B/C · Anbieterangaben zum Abrufdatum** Zugänglichkeit bezieht sich auf dokumentierte Produkte bzw. einzelne eingesehene Dokumente. Keine abgerufenen Massendaten, keine Dienstgüteprüfung, keine kostenpflichtige Nutzung. Frei einsehbar belegt für sich kein Recht zur Weiterverteilung.

| Angebot | Zugang und Kosten nach Quelle | Fachlicher Wert und Grenzen |
|---|---|---|
| SLF Datendienst [D15] | Beschriebene Standardkanäle kostenfrei, CC BY 4.0. Historische Stations- und ausgewählte Modellwerte über measurement-data.slf.ch, aktuelle Daten über measurement-api.slf.ch, Bulletin als CAAML und Dokument. Sonderleistungen können kostenpflichtig sein. | Mess- und SNOWPACK-Werte auseinanderhalten. Publikationshinweise und Aktualität für Bulletins beachten. |
| IMIS Türliboden SCH2 [J7 D2 F13] | Öffentliches Stationsblatt, Datenkanäle über SLF. | 2332 m. Genannt sind u. a. Luft, Feuchte, Wind, HS, Boden, Schnee bei 25/50/100 cm, Haut, Flüssigniederschlag und **reflektierte** Kurzwelleneinstrahlung. Diese ist keine einfallende Globalstrahlung. Keine Vierkomponentenbilanz aus dem Blatt ableitbar. |
| SLF-Profilkarte und Tiroler Beobachtungen [K8 K5 U17] | Schweizer Sieben-Tage-Ansicht und [aktuelle Tiroler Zugänge](#tirol). Das zitierte LAWIS-Profil ist ein historischer Einzelbeleg. Keine pauschale Zusage für Archiv, Weiterverwendung oder kontinuierlichen Zugriff. | Schichten und Tests, Standortauswahl und Publikationsverzug. Einzelprofil nicht mit flächiger Verteilung gleichsetzen. |
| Euregio [C7] | Bulletin in mehreren Sprachen als CAAML v6 JSON und XML, CC BY 4.0. Eigene Stationsdaten und Ereignisse nach detailliertem Geltungsbereich. | Fremde Stationsbetreiber ausgenommen. Vor 01.10.2026 erfasste und importierte LAWIS-Ereignisse sind aus der beschriebenen Ereignislizenz ausgenommen. Medienrechte, Attribution, Integrität und faire Nutzung getrennt beachten. |
| Bayern [J4 A13] | LWD veröffentlicht JSON und XML nach CAAML v6 in Deutsch und Englisch unter CC BY 4.0. Vorgaben zu Quelle, aktuellem Original und Gültigkeit beachten. | Pflichtlektüre bleibt der gesamte Regionaltext mit möglichen Updates. |
| DWD CDC [D1] | Öffentliche Tagesdaten more_precip v24.3, CC BY 4.0, Tabellen mit Qualitätsangaben. | SH_TAG und NSH_TAG in cm, Niederschlag und Form je Verfügbarkeit. Zeitbezug und Sonderwerte prüfen. Kein Verlauf innerhalb eines Sturms. |
| GeoSphere Messnetz [J6 C9] | Öffentliche Anzeige alle zehn Minuten, aktuelle Werte vor Qualitätsprüfung. Open-Data-Angebote kostenfrei, Sonderdienste getrennt. | Temperatur, Feuchte, Wind mit Spitzen, Niederschlag und Sonne. Der beschriebene Niederschlagstag läuft von 6 bis 6 Uhr. Fehlende Anzeige kann veraltete Messung bedeuten. |
| SNOWGRID-CL v2.1 [C1] | Österreich, CC BY 4.0, Datenzugang u. a. über HTTP, 1 km und täglich, Metadaten ab 1961. | Analyse von HS und SWE. Geeignet für regionale Vorgeschichte und Schneearmut. Kein Schichtprofil und kein Stundenprodukt. |
| GeoSphere C-LAEF AlpeAdria [K2 K9 K10] | Kostenfreier dokumentierter 1-km-Datensatz unter CC BY 4.0, stündliche Werte, dreistündliche Updates laut Katalog. Älteres AROME und interpoliertes 2,5-km-Produkt getrennt behandeln. | Beim 2,5-km-Nachfolgeprodukt stehen Beschreibung und Metadaten zur Aktualisierung im Konflikt. Das 1-km-Produkt weist am 27.12.2026 einen laufenden Zeitraum aus. Keine Garantie eines historischen Vorhersagearchivs. Der deterministische Lauf liefert keine Ensemblewahrscheinlichkeit. |
| SNOWPACK [D3 D15] | Quelloffenes Schichtmodell, ausgewählte Standardausgaben des SLF verfügbar. Eigene Modellrechnung benötigt Antriebsdaten, Rechenaufwand und Validierung. | Zeitliche Schichtung am Modellstandort. Virtueller Hang und lokale Schwachschicht sind unterschiedliche Evidenz. |
| Alpine3D [C4] | Quelloffenes Modell, öffentliche Dokumentation und Codezugang. Keine allgemeine kostenfreie fertige operative Flächenprognose belegt. | Verteilte Prozesse mit Gelände und meteorologischem Antrieb. Rechen- und Datenbedarf höher. Eingabefehler wirken räumlich fort. |
| swissALTI3D [C6 G15] | Standarddaten als kostenlose OGD. Produktinfo nennt Raster 0,5, 2, 5 und 10 m. | Gelände ohne Bebauung und Bewuchs, Höhenstand regional verschieden. Gletscher und veränderte Kanten gesondert prüfen. |
| Bayern DGM1 [J1] und Tirol [K1] | Bayern 1 m kostenfrei, Höhenbezug DHHN2016. Tirol blattweise 0,5 m GeoTIFF oder 1 m XYZ, landesweit 5 und 10 m gratis. | Grundlage für Neigung, Exposition und Horizont. Gelände- und Oberflächenmodell unterscheiden. Auflösung ist keine vertikale Genauigkeit. |
| Sentinel-2 [C5] | Daten frei zugänglich über Copernicus, vier Bänder mit 10 m, weitere gröber. | Optische Schneefläche bei Sicht. Wolken, Schatten, Wald und Mischpixel, keine direkte Mächtigkeit. Bei Nutzung mehrerer Bänder zählt auch deren gröbere Auflösung. |
| Unfall- und Ereignisdaten [C8 D15 C7] | SLF über EnviDat kostenlos gemäß Nutzungsbedingungen, allgemeine Unfallreihe ab 1970/71, tödliche Fälle ab 1936/37. Euregio mit genannten Einschränkungen. | Unfälle erfassen nur einen Teil aller Lawinen. Ein Ereigniskataster erfordert Gebiet, Erfassungsmethode und Vollständigkeitsprüfung. |
| White Risk [S3 J3] | Basis eingeschränkt kostenfrei, Standard laut FAQ beim Abruf 29 CHF pro Jahr. Keine kostenpflichtigen Inhalte verwendet. | Ausbildung und Planung, kein Beleg für offenen Datenexport oder freie Kartenübernahme. |
| Webcams und lokale Meldungen | Anbieterabhängig. Nur bei bestätigtem Zeitstempel, Sichtfeld, Nutzungsrecht und konkretem Befund als Beobachtung einordnen. Kein universeller kostenloser Datenzugang belegt. | Hilfreich für Wolkenband, sichtbare Schneelinie und Aktivität. Ein fehlender Blick auf die Route ist kein negativer Befund. |

## Fachliche Priorität

1. **Unverzichtbar** sind vollständige Warninformationen mit Gültigkeit, alle relevanten Einzugsräume und eine belastbare Zuordnung von Messort, Sensor und Zeitpunkt.
2. **Größter Erkenntnisgewinn** entsteht durch höhengestaffelte Niederschlagsphase, freie Windmessung plus geschützte Schneeaufnahme, Tₛ und tatsächliche Strahlungskomponenten. Parallel saisonale Schichtmarker und Profile pflegen.
3. **Für die Überprüfung** datierte Beobachtungen von Tragfähigkeit, Erstbefeuchtung und Varianten zusammen mit früheren Prognosefassungen heranziehen. Auch abgebrochene Touren und negative Befunde berücksichtigen.
4. **Ergänzend** Schichtmodelle, Geländestrahlung und Satelliten nur gegen unabhängige Beobachtungen bewerten. Kein Mehrheitsentscheid zwischen Produkten mit gleichem Antrieb.

[Offene Fragen](ski_research_gaps.md) · [Quellen](ski_sources.md)

---

**Quellen dieses Kapitels** · [A7](ski_sources.md#a7) · [A13](ski_sources.md#a13) · [B1](ski_sources.md#b1) · [B7](ski_sources.md#b7) · [B18](ski_sources.md#b18) · [C1](ski_sources.md#c1) · [C4](ski_sources.md#c4) · [C5](ski_sources.md#c5) · [C6](ski_sources.md#c6) · [C7](ski_sources.md#c7) · [C8](ski_sources.md#c8) · [C9](ski_sources.md#c9) · [C10](ski_sources.md#c10) · [C12](ski_sources.md#c12) · [C13](ski_sources.md#c13) · [C15](ski_sources.md#c15) · [C18](ski_sources.md#c18) · [D1](ski_sources.md#d1) · [D2](ski_sources.md#d2) · [D3](ski_sources.md#d3) · [D7](ski_sources.md#d7) · [D8](ski_sources.md#d8) · [D9](ski_sources.md#d9) · [D10](ski_sources.md#d10) · [D11](ski_sources.md#d11) · [D15](ski_sources.md#d15) · [D18](ski_sources.md#d18) · [E1](ski_sources.md#e1) · [F5](ski_sources.md#f5) · [F7](ski_sources.md#f7) · [F9](ski_sources.md#f9) · [F10](ski_sources.md#f10) · [F13](ski_sources.md#f13) · [F14](ski_sources.md#f14) · [G8](ski_sources.md#g8) · [G10](ski_sources.md#g10) · [G15](ski_sources.md#g15) · [H1](ski_sources.md#h1) · [H3](ski_sources.md#h3) · [H8](ski_sources.md#h8) · [I1](ski_sources.md#i1) · [I6](ski_sources.md#i6) · [J1](ski_sources.md#j1) · [J3](ski_sources.md#j3) · [J4](ski_sources.md#j4) · [J6](ski_sources.md#j6) · [J7](ski_sources.md#j7) · [K1](ski_sources.md#k1) · [K2](ski_sources.md#k2) · [K3](ski_sources.md#k3) · [K5](ski_sources.md#k5) · [K8](ski_sources.md#k8) · [K9](ski_sources.md#k9) · [K10](ski_sources.md#k10) · [P1](ski_sources.md#p1) · [P2](ski_sources.md#p2) · [P3](ski_sources.md#p3) · [S3](ski_sources.md#s3)

<a id="tirol"></a>

## Tirol · Ereignisse, Profile und Messungen

Seit der Umstellung 2026/27 führen die [Informationen des Lawinenwarndienstes Tirol](https://blog.avalanche.report/at-07/2026/11/22/mit-neuen-werkzeugen-in-die-saison-2026-27/) zu [Lawinenereignissen](https://lawinen.report/incidents), [Schneeprofilen](https://lawinen.report/profiles) und [Wetterstationen](https://lawinen.report/weather/stations). Beobachtungszeit, Ort, Höhe, Exposition, Publikationsstand und mögliche Mehrfachmeldung prüfen. Ein fehlender Eintrag besagt nicht, dass nichts abgegangen ist. Bei geänderten Zugängen vom zuständigen Dienst ausgehen. Die verlinkten Produkte sind keine Bestätigung der momentanen Datenverfügbarkeit.

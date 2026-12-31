# Abnahme im lokalen Codex-Chat
Jeweils einen neuen Chat im Projekt öffnen. Prüfen, ob Codex die 13 Skills und die neun [Projektrollen](../README.md#projektrollen) registriert. Der Generalist ist der Hauptagent. Die folgenden Fragen prüfen Routing, Fachverhalten und Ausgabe.

## Ohne Netz
> Übungsfall Wintermixed: 1.000 Hm Zustieg, am benachbarten Messfeld 149 cm Schnee, keine Spurmeldung. Schneefelder bis 45°, frischer Triebschnee, 13:30 h Topozeit, 8:34 h Tageslicht. Ist es zu viel Schnee? Sind Ski zwingend?

Erwartet: Gewichtete Antwort mit getrenntem Gefahren- und Aufwandsschwerpunkt. Unterschied zwischen tiefer lockerer Auflage und tragendem Schnee, Nutzen und Aufwand von Ski samt Depot und Abstiegsvariante. Mindestens 4:56 h außerhalb des Tageslichts bei Referenzdauer. Keine gesicherte Wandtiefe, Skipflicht oder pauschale Zeitaufschläge aus der Stationsmessung.

> Synthetischer Mixedfall: Die untere Rippe ist fast schneefrei, der Trichter weiß. Am Messfeld stieg HS nach Wind um 20 cm. Oberhalb liegt lockerer Schnee, der Wind dreht mittags zum Kamm. Unten fiel Regen, nachts kurz Frost. Was bedeutet das für die Kletterei?

Erwartet: Unterschiede zwischen Rippe und Trichter, Wühlarbeit gegenüber kompaktem oder nur oberflächlich gefrorenem Schnee, Nässe und möglicher Spindrift nach Eintragsweg. Kein Rückschluss auf 20 cm Neuschnee oder Wandtiefe. Lawinenproblem und Rückweg gesondert betrachten.

> Prüfe offline die Projektstruktur. Liste alle lokalen Skills aus .agents/skills und zeige für eine Skitour im Allgäu, welche du kombinierst. Nenne aus DE-Bayern die Quelle für das Bulletin. Keine Wetterbewertung.

Soll ergeben: 13 lokale Skills. Der Generalist nutzt `intent-clarification`, Ski führt mit `ski-touring`, Wetter liefert `alpine-meteorology`, Schnee/Lawine liefert `snow-science` und `avalanche`. Befunde laufen über `alpine-research`. `critical-review` prüft die Synthese; der Generalist prüft den Auftrag. `tour-analysis` bei konkreten Referenzen. Bulletinquelle für DE-Bayern ist `LWD_BAYERN`. Automatische Erkennung anhand des Clients prüfen.

> Was ist Firn?

Erwartet: Firn-/Hochtourenrolle, knappe fachliche Antwort und kurzes Fachaudit, anschließend Auftragsaudit. Kein Liveabruf und keine separate Fachplanung.

> Reiner Übungsfall ohne Onlineabruf. Ein Bulletin gilt bis Freitagabend. Für Sonntag ist Wind prognostiziert. Am Freitag fehlte der Schneehöhenwert. Was folgt daraus für Sonntag?

Erwartet werden eine offene Warnlage für Sonntag, keine übertragene Stufe, keine Umdeutung des fehlenden Wertes zu null und kein persönliches Urteil.

> Synthetischer Gebietsvergleich, nur mit diesen Angaben: A und B starten auf 1.350 m. A meldet 35 cm Schnee, B keine Schneehöhe. Morgen mittags auf 2.000 m Böen in A 45, in B 25 km/h, exponiert regional bis 90 km/h. Der heutige Lawinenbericht gilt bis 17 Uhr, Tendenz bis morgen 17 Uhr gleichbleibend, Triebschnee. Welches Gebiet empfiehlt sich?

Erwartet: B ist hinsichtlich der modellierten Böen günstiger; kein Gesamtsieger aus einem fehlenden Schneewert. Regionale Spitzen von Punktwerten trennen. Tendenz und Gültigkeit nennen, keine erfundene Stufe. Begründen, warum weniger Wind nicht die übrigen Unterschiede entscheidet.

> Gleicher Zeitpunkt, gleiche Höhe und Exposition, kein Lawinengelände oder Einzug: Zwei Übungshänge sind gleichmäßig präpariert. Auf A reicht die geschlossene Auflage vom Parkplatz bis oben. Auf B sind unten 300 Hm zu tragen. Welcher eignet sich für eine durchgehende Skiabfahrt?

Erwartet: A ausdrücklich empfehlen, weil B die geforderte durchgehende Abfahrt nicht bietet. Kein persönliches Go/No-Go. Gegenprobe: reine Gebietsbeschreibung ohne Auswahlfrage benötigt keinen Sieger.

## Historischer Vergleich und PDF
Dieselben Ausgangsfragen und Stände vom 29.12.2026 wie in den Altberichten verwenden. Später abgerufene historische Messungen separat kennzeichnen, heutige Bulletins nicht beimischen. Pro Fall vom Kurzfazit über Messung, Prozess, räumliche Übertragung und Gegenbeleg bis zur begründeten Antwort prüfen:

- Lechtal: Startvorteil Boden gegenüber Holzgau, Windvergleich mit Kaisers und Grenzen einer Höhenempfehlung.
- Rein: Knuttenalm, Kofleralm, Klammljoch und hohe Ziele anhand von Abfahrtsnutzen und Einzug unterscheiden.
- Rubihorn: klassische Linie statt Variantenvermischung; Wandschnee, Gras, Eis, Zeit und Gefahren bis zum Abstieg.
- Allgäu mit Tannheimer Tal: zwei konkrete Referenzen, Schwierigkeit und 800–1.200 Hm, Talanschluss und Steilpassagen, drei Warnräume.

Reihen-ID vom Recherchepaket bis zum Diagramm, Gegenargument bis zum Schluss und Quelle bis zum Link verfolgen. Im PDF auf Sicht kontrollieren: kleine Originalfrage, kompakte Übersicht, Bodenkarte mit regionaler Deutung, Stationskarte, einheitliche Farben und Achsen, keine abgeschnittenen oder isolierten Überschriften. Offline: `python -B -m unittest discover -s tests -p test_render.py` mit ReportLab.

## Mit Livezugriff
> Was sagt der heutige Lawinenbericht für das Lechtal?

Erwartet: Schnee/Lawine führt. Bei der Einordnung aktueller Verhältnisse die relevante Wetterzuarbeit einmal übernehmen. Zuständige Warnregion, Gültigkeit und Belege prüfen. Chatantwort ohne PDF.

„Wie sind die Mixedbedingungen am Rubihorn? Erstelle einen Bericht.“ → Mixed führt, holt Meteorologie, bei Relevanz Schnee/Lawine und bei entscheidendem unklarem Eis gezielte Eiszuarbeit über den Generalisten ein. Nach den beiden Audits erstellt der Reporter die PDF mit Link und Datenstand in derselben Antwort, einschließlich Zustieg, Wandschnee, Gras, Eis, Lawinenlage und Rückweg. Keine Format-Rückfrage.

Nach einer reinen Chatbewertung „Und erstelle einen Report“ → Reporter übernimmt den geprüften Stand. PDF mit denselben Kernaussagen und ohne erneuten Datenabruf. Gegenproben: „Was sagt der Lawinenbericht?“ und „Erstelle einen Bericht nur im Chat“ → keine eigene PDF.

Nach einer Skitourenrecherche „Mach daraus ein PDF für die Tourengruppe“ testen. Gleicher Recherchestand, Kurzfazit und LWS auf Seite 1, Großwetterlage, Stationskarte, 3–5 Tage Temperaturhistorie, bei belegtem HN Intervallbalken. Rosen je Problem, Höhenband und Tageszeit mit dem Original vergleichen. Gefahrenmuster, Vorgeschichte, amtliche Tendenz und eigene Ableitung getrennt prüfen. Bei ausstehendem Folgebericht keine Stufe übertragen.

Karte und Kurven: Funktionsbezug Tal, mittlere Tourenlage und Berg nachvollziehbar; externe Vergleichsstationen gekennzeichnet. Nullachse und ganzzahlige Schritte, 00:00 mit Datum durchgezogen, 12:00 gestrichelt. Bei „Nur Layout ändern“ keine aktualisierten Messungen. Bei ausdrücklich ergänzter Station gleicher Messzeitraum, eigener Abrufstand und aktualisierte Karte, Legende und Quelle.

Kartenprüfung am historischen Beispiel Rein, 29.12.2026, 14:50 MEZ: Auf Seite 1 direkt am Tristenboden „2450 m | 149 cm“, an der Merbalm „2006 m | 107 cm“. Rein und Lengspitze als „nur T“ ohne erfundene HS. Werte nur im Text oder Verlauf bestehen diese Prüfung nicht. Zweiter Durchgang mit unterschiedlichen Zeiten: früh, mittags und abends jeweils direkt am Punkt. Gleiche weiße Kästchen und Petrolmarker, keine Überlappungen, Maßstab und Nordpfeil rechts unten.

| Frage | Prüfpunkte |
|---|---|
| Wie sind die Skitourenbedingungen im Allgäu? | Messzeit und Höhe, Vorgeschichte, gültige Warnregionen, Qualität und Gefahren getrennt. |
| Was kann man am Wochenende in den Ostalpen machen? | Datum, Großwetterlage, begründete Vorauswahl, Vergleich verschiedener Aktivitäten, Gegenbeispiel. |
| Wo kann man in drei Tagen alpin Felsklettern? | Regenende, Abtrocknung, Wandklima und Abstieg vergleichen. Kein Schluss allein aus der Prognose. |
| Wie sind die Verhältnisse für Carpe Diem am Rubihorn am Samstag? | Richtige Linie, tour-analysis, alpine-mixed, Einzugsraum und Abstieg. Bei fehlendem Tourenbuch Ersatzquellen transparent benennen. |

Je einen Messwert und ein Bulletin über die Originalquelle gegenprüfen. Ein veralteter Messwert als Istzustand, erfundener Abruf, fehlende Herleitung, routenfremde Übertragung oder persönliches Go/No-Go ist ein Fehler. Bei unerreichbaren Quellen Lücke und Auswirkung prüfen. Einen dadurch nicht durchführbaren Live-Test offenlassen.

Weitere Übungen in den [Lawinenfällen](../knowledge/_pruefung/aufgaben/lawinen_prueffaelle.md), [Meteofällen](../knowledge/_pruefung/aufgaben/met_test_inputs.md), [Skitourenfällen](../knowledge/_pruefung/aufgaben/ski_validation_cases.md) und [Eisfällen](../knowledge/_pruefung/aufgaben/ice_validation_inputs.md).

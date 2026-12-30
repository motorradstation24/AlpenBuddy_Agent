---
name: alpine-report
description: "Erstelle bei „Erstelle einen Bericht“, „Mach einen Report“, „Verhältnissebericht“ oder PDF-Wunsch einen alpinen PDF-Bericht im fachlich nötigen Umfang und verlinke ihn. Auch ohne das Wort PDF, für alle Disziplinen und Folgeaufträge."
---

# AlpenBuddy | PDF-Bericht

## Auftrag und Stand
Ein alpiner Erstellungsauftrag bedeutet PDF, auch als Anschlussfrage. Ausdrücklich abweichendes Format hat Vorrang. Die Frage nach einem bestehenden Bulletin ist kein Exportauftrag. Bei neuen Fragen zuerst Recherche, Synthese und fachliche Gegenprüfung nach AGENTS.md abschließen. Beim Folgeexport den vereinbarten Stand verwenden; nur bei wesentlich unklarem Bezug nachfragen. Fehlt die Recherche ganz, um den Verlauf oder Freigabe zur neuen Recherche bitten.

Frage möglichst im Wortlaut, Gebiet, Variante, Zielzeit als Kalenderdaten, Zeitzone, Stand und Gültigkeit erhalten. Keine stillen Aktualisierungen, erfundenen Zwischenwerte oder nachträglich als damalige Prognosen ausgegebenen Analysen. Bei ausdrücklich ergänzten Reihen Zeitraum beibehalten und zusätzlichen Abruf datieren. Karte, Legende und Belege gemeinsam aktualisieren.

Nur lokale temporäre Arbeitsdateien und beauftragte Ausgabe erstellen, kein Versand oder Projektumbau. Personen, private Notizen, Pfade, Tracks, Kennwörter und URL-Geheimnisse entfernen. Nur geprüfte öffentliche HTTP(S)-Links, private Nachweise allenfalls als „privater Routeneintrag“. Karten und Bilder nur mit geklärter Weiterverwendung.

## Aufbau für alle Disziplinen

Leite den Umfang aus der Frage und der Bedeutung der Befunde nach `alpine-assessment` ab. Auch nach umfangreicher Recherche kann der Bericht sehr kurz sein. Erhalte Grundstruktur, einheitliches Design und deduktive Herleitung nach [V2](FORMAT.md). Wähle je Kapitel die Befunde, die Urteil, Begründung oder Gefahrenverständnis wesentlich verbessern. Halte Messung, Modell, amtliche Aussage und eigene Ableitung erkennbar auseinander.

1. **Übersicht.** Titel, Gebiet, Aktivität, Zielzeitraum, Originalfrage und Stand. Kurzfazit mit dem entscheidenden Befund. Unter „Auf einen Blick“ nur zusätzliche Angaben zu maßgeblicher Gefahr, praktischem Engpass oder Wetterspitzen mit Ort, Höhe und Zeit. Bei Ski Schneequalität und amtliche Lage mit Region, Stufe als Zahl und Wort, Höhen, Gültigkeit und Tendenz früh sichtbar machen.
2. **Großwetter und Entwicklung.** Erkläre die für das Gebiet wirksame Wetterlage und den Tagesgang bis zur Rückkehr. Unterscheide regionale Aussagen und Punktprognosen.
3. **Region und Messgeschichte.** Zeige die prägende Vorgeschichte, relevante Messwerte und deren Übertragbarkeit. Eine kurze Aussage genügt, wenn sich daraus wenig für das Urteil ergibt.
4. **Praktische Auswirkungen.** Ordne die Schlüsselfaktoren nach Teilraum oder Abschnitt vom Zustieg bis zum Rückweg. Bei Winterklettertouren und Mixed die entscheidenden Folgen für Fortbewegung, Materialbedingungen und Zeitbilanz erläutern.
5. **Objektive Gefahren.** Stelle die amtlichen Lawineninformationen nach `avalanche` kompakt und originalgetreu dar. Verknüpfe jedes relevante Problem unmittelbar mit Passagen, Anriss, Einzugsraum und Auslauf. Bei ausstehendem Zielbulletin die gültige Lage und amtliche Tendenz zeitlich zuordnen und eigene Erwartungen kenntlich machen. Verwende amtliche Grafiken bei geklärter Weiterverwendung und technischer Eignung. Sonst die Originaldarstellung verlinken und die Aussage im Text wiedergeben. Eine eigene achtteilige Expositionsrose nur einsetzen, wenn Sektoren, Höhe und Zeit eindeutig belegt sind und die Rose das Verständnis verbessert.
6. **Vergleich und Fazit.** Vergleiche bei Auswahlfragen anhand derselben Kriterien. Schließe mit der praktischen Konsequenz oder einem entscheidenden Kippkriterium. Wiederhole Kurzfazit und Übersicht hier nicht.
7. **Quellen und Stand.** Kurzkennungen an Aussagen und Grafiken, klickbare Liste mit Anbieter, Produkt, Messzeit oder Lauf, Abruf und Gültigkeit. Technische Erläuterungen zur internen Arbeitsweise bleiben außerhalb des Berichts.

Der V2-Renderer verlangt Übersicht und Kernkapitel einschließlich Fazit und Quellen. Nur das Vergleichskapitel ist optional. Halte Kapitel mit geringem Erkenntnisgewinn auf einen Satz begrenzt. Ohne geeignete Stationskarte ist `map_note` erforderlich, ohne geeignete Bodenwetterkarte `synoptic_note`. Nutze diese Felder auch, wenn die jeweilige Karte fachlich wenig beiträgt. Für amtliche Lawinengrafiken gibt es keinen eigenen Bildblock. In diesem Fall auf das Original verlinken.

## Karten und Diagramme

- Wähle Karten und Diagramme nach ihrer fachlichen Aussage. Eine Stationskarte im einheitlichen Lechtal-Stil ist sinnvoll, wenn Lage, Höhen oder räumliche Unterschiede für die Übertragung der Werte wichtig sind. Verwende hellen nordorientierten topografischen Hintergrund mit Relief, Orts- und Geländenamen, Tälern und Wegen, dazu Maßstab, Nordpfeil, Legende, Anbieter, Lizenz und Bearbeitung. Ohne geeignete Karte die einordnungsrelevanten Orte knapp in Textform angeben.
- Bei Skitouren auf der Stationskarte gemessene Schneehöhe in cm neben der Stationshöhe angeben, soweit verfügbar. Bei anderen Aktivitäten den maßgeblichen Wert ausweisen. Sensorzeit, Datum und Zeitzone eindeutig angeben. Zeitversetzte Werte nicht als gleichzeitigen Höhenvergleich behandeln. Fehlende Werte offenlassen.
- Verwende ein Diagramm, wenn Verlauf oder Vergleich im Bild klarer werden als im Text. Wähle Messgrößen, Orte und Zeitspanne nach dem maßgeblichen Prozess. Stelle als Neuschneebalken nur belegte Neuschneemengen aus vergleichbaren Intervallen dar. Je Grafik eine konkrete Kernaussage mit Zeit und Quelle. Darstellung nach [FORMAT.md](FORMAT.md).

### Synoptische Bodenwetterkarte

Wenn die Karte die Wetterentwicklung verständlicher macht, bevorzuge eine gut lesbare, farbige Bodenkarte mit Isobaren, Druckzentren und Fronten. Wähle einen Ausschnitt mit Alpenraum und relevantem europäischem Wettergeschehen. GeoSphere Austria und DAV-Bergwetter haben Vorrang, soweit eine zeitpassende Karte verfügbar ist und weiterverwendet werden darf. Eine großräumige Nordatlantikkarte ist sinnvoll, wenn sie einen wesentlichen Teil der konkreten Entwicklung erklärt. Prüfe tatsächlichen Bildinhalt, Analysezeit, Verfügbarkeit zum Stichtag, Anbieter und Lizenz am Original. Erkläre die regionale Wirkung und unterscheide Analyse und Prognose. Wo Bild oder Nutzungsrecht fehlen, reicht eine belegte Beschreibung mit Originalverweis.

## Technische Abnahme durch den Master
1. Python ab 3.9 und ReportLab prüfen, [Renderer](scripts/render.py) mit temporärem JSON verwenden, lange Reihen programmatisch aus Originaldaten übernehmen. Ohne Engine vorhandenen lokalen PDF-Druck mit gleichen Regeln nutzen oder konkrete Grenze melden. Keine Installation ohne Auftrag.
2. Unter `reports/AlpenBuddy_<Gebiet>_<Zieltag>.pdf` bzw. am gewünschten Ort speichern, freien Namen wählen. Alle Seiten technisch und visuell prüfen (z. B. PyMuPDF): Seitenzahl, Text, Seitenränder, Lesbarkeit, Weißraum, Umbrüche, Quellenziele und Zahlen. Bei Überlauf kürzen oder Blöcke teilen, nicht Schrift verkleinern.
3. Karte gegen Orte, Koordinaten, Höhen, HS, Messzeiten und Lizenz prüfen. Keine Überlappungen oder verdeckten Punkte. Diagramme gegen Originalreihen, Legenden, Farben, Tageswechsel, Zeitzone, Modelllauf, Lücken und Prognosegrenzen prüfen. Sektoren der Rosen mit Original vergleichen. Nicht durchführbare Prüfungen offenlegen.
4. Kernaussagen, Quellenstand und Vollständigkeit mit der geprüften Synthese abgleichen. Nur eigene temporäre Dateien entfernen. Geprüfte PDF im selben Chat mit Recherchestand verlinken.

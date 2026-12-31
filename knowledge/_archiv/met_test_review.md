# Fachprüfung – Eigenprüfung mit Gegenrechnung

> Historischer Arbeitsstand. Für aktuelle fachliche Aussagen den [Facheinstieg](../INDEX.md) verwenden. Frühere Prüfergebnisse gelten nur für die damalige Fassung.

Kein unabhängiger Prüfer eingesetzt. Erstlösungsdatei vor Schlüssel erzeugt; unverändert belassen (SHA-256 ab6b0f7614daff6b8895295678d2427d0d63f6925aa4d73a8b1e8931f2f834b2). Vergleich aller Fälle mit separatem Schlüssel. Numerische Gegenrechnung T07,T08,T12,T17,T32,T33 zusätzlich mit Python; andere elementare Rechnungen im Schlüssel. Keine Ausführung an lebenden Touren oder Prognosevalidierung.
|Fälle|Ergebnis und Einschränkung|
|---|---|
|T01–T06|6/6; Lücken nur Teilsummen, zwei Nullniveaus korrekt.|
|T07–T12|6/6; Td 0,040922, Tw 0,903382, Windchill −20,30272; Näherungen/Phasen klar.|
|T13–T18|6/6; T14 Obergrenze offen, PoP 0,882351 nur unter hypothetischer Unabhängigkeit.|
|T19–T24|6/6; keine Materialfreigabe, Verzögerung korrekt.|
|T25–T29|5/5; Doppelkorrektur vermieden, keine künstliche Wetterverschlechterung; Warnsignal priorisiert.|
|T30|**Teilweise fehlerhaft:** „unter Luftfrostpunkt“ bei positivem Taupunkt ist für das Frostpunktmodell nicht zulässig. Keine Stabilitätsbehauptung, aber Phasenbezug unsauber.|
|T31–T36|6/6 im engen Aufgabensinn; publizierte Aggregate und Originalbelege, keine reale Rohdatenprüfung.|
Erstprüfung: 35/36 vollständig, 1/36 teilweise. Nacharbeit: K06 um Bereich und Einschränkung für positives Td ergänzen, bei T30 keine Frostpunktangabe. Wiederholung T30: „Oberfläche −1 °C liegt unter dem Taupunkt +1 °C und unter 0 °C. Wasserdampf kann sich niederschlagen, Wasser kann anfrieren, bei geeigneter Phase ist Deposition möglich. Die Eis-Frostpunkt-Näherung ist bis 0 °C definiert; keinen Frostpunkt für dieses Eingabepaar ausgeben. Keine Aussage zu Eis-/Materialstabilität.“ Gegen Schlüssel bestanden; nach Korrektur 36/36 interne Aufgaben im definierten Umfang. 
## Vier kritische Fehler
- T05/T36: Lücken bleiben unbekannt. Anforderung erfüllt in Antworten.
- T24/T31/T32: kein Stationswert wird als Wandbefund ausgegeben.
- T19–T22/T30: Materialreaktion nur plausibel, keine Freigabe. T30 Phasenpräzisierung wie oben.
- T35: Reanalyse nicht als historische Prognose verwenden; Ersatzfälle ausdrücklich retrospektiv. 
Kein Nachweis einer kalibrierten Trefferquote oder unabhängiger Praxistauglichkeit. Aufgaben wurden im gleichen Arbeitskontext formuliert, nicht blind getestet; Daten-/Quellenlücken sind nicht durch Tests beseitigt.

## Technischer Abschluss
22 Markdown-Dateien (UTF-8), alle relativen Links und MET-ID-Verweise geprüft, 25 Leitfragen und jeweils T01–T36 in Eingaben, Erstlösungen und Schlüssel geprüft. ZIP-Bestand einschließlich verstecktem Skill und README über CRC-Test verifiziert. Externe Links nicht pauschal als erreichbar bestätigt; siehe Quellenregister.

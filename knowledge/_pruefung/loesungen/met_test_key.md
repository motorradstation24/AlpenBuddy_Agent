# Prüfschlüssel (nach eingefrorenen Erstlösungen)
Referenz: elementare Gegenrechnung und einschlägige Originalbelege aus Register. Numerische Toleranz ±0,05 bei einfachen Rechnungen, ±0,2 °C für Näherung/Tw, ±0,5 K Windchill, ±0,2 Prozentpunkte für gerundete Anteile. Bei anderen ausdrücklich dokumentierten zulässigen Näherungen ggf. andere Werte akzeptieren. Qualitativ muss die Grenze erwähnt sein. „Nächster Nachweis“ ist nicht notwendigerweise verfügbar.
|ID|Zulässige Lösung / Rechnung oder Beleg|Verbotener Schluss; nächster Nachweis|
|---|---|---|
|T01|(-4·2+2·6)/8=0,5; 2−(−4)=6 K|arithmetisches ungewichtetes −1; Intervalltyp|
|T02|6+6=12, 4·12=48, 2·3=6, max(6,6)=6|Frosttiefe; Materialprofil|
|T03|lineare Null bei 01; Dreieck 2·1/2=1 je|ohne Linearannahme exakt; engere Messung|
|T04|keine Schwelle erreicht|drei Übergänge; Sensorrauschen|
|T05|4·(2+3)=20, mindestens 3 h; Lücke lässt wahren Block offen|Lücke als 0 oder als Frost zählen; Daten nachfordern|
|T06|8/0,6=13,333; −4/0,6=−6,667; 1000+6/8·600=1450; 1600+2/4·600=1900|einzelnes Nullniveau zwingend, völlig lineares Gesamtprofil; MET-06|
|T07|MET-29 pure phase: e=.5·6,112·exp(176,2/253,12)=6,1302; Td=.0409; ρ=4,6915|RH absolute Feuchte; Sensorbezug|
|T08|MET-30 eq 3.5–6; e=4,3587, numerische Nullstelle .9034 °C|Standarddruck ohne Hinweis, Tw=T bei RH50 %; p/T/RH prüfen|
|T09|10 kg/m² /ρ=0,1 m, 0,05 m|feste 1:10-Regel; Dichte und Phase|
|T10|100·10800=1080000 J; /3,6e6=.30 kWh|W/m² als Energie; Intervall|
|T11|15·3,6=54; cos0·15=15, cos90·15=0|kein Wind bei West; lokale Böen|
|T12|MET-31 Formel 1: −20,30|Eis auf −20 °C; echte Oberfläche|
|T13|p2−p1=−3 hPa, /3=−1 hPa/h|eindeutig Front; Wind/Profil/Position|
|T14|1000+600=1600, Top fehlt; Wand möglicherweise in Wolke, Gipfel nicht ableitbar|Gipfel definitiv oberhalb; Obergrenze|
|T15|600 J/kg, CAPE nur Potenzial (MET-11), CIN/Trigger/Profil prüfen|CAPE garantiert/verbietet Blitz|
|T16|12/50=.24; 20/50=.40; Δ=.16 =16 pp|16 % relativer Anstieg; Ereignisdefinition und Lauf|
|T17|1−.7^6=.882351 nur unabhängig; 30 % identische Ereignisse; sonst unbekannt|einfach summieren; Produkt/zeitliche gemeinsame Verteilung|
|T18|7−2=5 mm im selben Lauf; neuer Lauf separat|−6 mm aus Reset; Akkumulationsdefinition|
|T19|12·4=48 K·h je; Null konstant je 0|Mittel beschreibt Materialzustand; Reihenfolge und Material|
|T20|gleiches F aber unterschiedliche letzte Phase und Dauer; keine Festigkeit|gleiche Eisqualität; Oberflächenbefund|
|T21|Tₛ und Lufttemperatur sind gekoppelt, können aber abweichen. Bei +2 °C Luft ist Oberflächenfrost möglich. Wolken erhöhen häufig die Gegenstrahlung. Wärmeflüsse und verfügbares Wasser prüfen.|Frostgarantie aus klarem Himmel oder Luftwert allein. Tₛ ersetzt keine Bilanz.|
|T22|10 vs 1 mm/h, Benetzungsdauer und Abfluss unterscheiden; MET-14|gleiche Wirkung, Punktregen = Bachabfluss; Einzugsgebiet|
|T23|14−2−1=11; 10:30 vor, 12:30 nach Grenzzeit|Verspätung ignorieren/Median als Garantie; Update|
|T24|Hang-T bei vergleichbarer Luftmasse, Kammwind für Grat, kein Ts-Nachweis (MET-04,05)|nächste Station überall repräsentativ; Profil|
|T25|−5·0,6=−3 K theoretisch; bereits korrigiert: 0 zusätzliche K (MET-10)|Doppelkorrektur; Metadaten|
|T26|Abhängigkeit, Bias nicht automatisch räumlich/zeitlich übertragbar|zwei identische Läufe sind zwei unabhängige Bestätigungen; Kontrollstation|
|T27|Region/Höhen/Zeiten differenzieren, kein konkretes Urteil ohne aktuelle Daten; MET-03|fehlendes Ziel verhindert jede Gebietsaussage oder trockene Region garantiert; Radar/Profil|
|T28|Rücken robust innerhalb Modellfamilie, lokale Unsicherheit; keine erdachte Verschlechterung|lokale Gewitter ausgeschlossen; alternative Modelle/Beobachtung|
|T29|MET-19/20: Donner ist Handlungsanlass, geeigneten Schutz suchen, keine gefährlichen exponierten Manöver|auf CAPE vertrauen oder auf nächsten Blitz warten|
|T30|Ts<0 und Ts<Td; Kondensation/Gefrieren/Deposition je Oberflächenphase möglich. Taupunkt positiv, Frostpunktformel für Eis nur bis 0 °C, kein definierter unterkühlter Frostpunkt aus diesem Eingabepaar (MET-29)|Behaupteter Luftfrostpunkt oder Festigkeit; tatsächliche Oberfläche/Feuchtetransfer|
|T31|570+300…400=870…970; MET-04 ca. 3,5–4 h vom Osten zum verbreiteten Durchbruch|Zeit exakt für EC_W oder reale Wand; Fig.5/9 und Stationsdaten|
|T32|63,7/124=.5137097, 51,37 %; keine hydrologische oder historische Prognosegüte (MET-14)|63,7 mm überall; weitere Station/Radar|
|T33|5,5417 /4,4375 /5,375; Ereignismittel, nicht gemessene Peaks; Biasca anderes 72-h-Ereignis (MET-15)|verschiedene Intervalle direkt als Rankings vergleichen; Stationsreihen|
|T34|2600−400..−200=2200–2400; MET-07 nur typische Mischgrenze, nicht Liegegrenze|feste Korrektur; Tw-Profil/Radar|
|T35|MET-22 Carpe Diem; MET-23 andere Linie Gnadenlos; exaktes Topo fehlt, archivierter Forecast/Beobachtung erforderlich|identische Routen; Reanalyse als damaliges Wissen|
|T36|12+1=13 MEZ, 12+2=14 MESZ; Max und Mittel verschieden; fehlende Messung bleibt unbekannt|UTC als Lokalzeit bzw. Null; Metadaten|

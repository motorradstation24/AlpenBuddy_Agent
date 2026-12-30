# Prüfstand der Auslieferung

## V2.4 Phase 1 · 30.12.2026

- Projektstruktur geprüft. Der Generalist und neun Projektrollen nutzen 13 Skills. Alle Skill-Köpfe als YAML und alle Rollendefinitionen als TOML geparst. Führende und gemeinsam genutzte Skills sind eindeutig zugeordnet.
- Frischer lokaler Codex-Kontext mit der V2.4-Projektanleitung geöffnet. Der Client erkannte alle 13 Projektskills und führte beide konfigurierten Modelle im lokalen Katalog. Die tatsächliche Rollenübergabe und Review-Nacharbeit in einem Modellturn bleiben für den Laufzeitvergleich offen.
- Vier Renderer-Regressionstests mit ReportLab bestanden. Die Fachdaten und der PDF-Renderer entsprechen der Git-Baseline `2.3`. Linkziele innerhalb des Projekts werden statisch geprüft. Die Erreichbarkeit externer Quellen und die fachliche Eignung der Wissensreferenzen sind offen.

## V2 · 30.12.2026
- 14 Skill-Köpfe und vier TOMLs geparst, lokale Verweise der Steuerungsdateien geprüft. 82 Quellen, 19 Routinglisten ohne fehlende IDs, 3.104 Stations-IDs. Parquet lesbar: 6.232 aktive Einträge, klassische Rubihorn-Variante zugeordnet. Die übrigen Vergleichstouren stammen aus den Vorberichten und öffentlichen Beschreibungen.
- Python 3.11.4, ReportLab 5.2.0 und PyMuPDF 2.3 für die Prüfung lokal in der Sitzung. Vier Renderer-Tests bestanden. Synthetisches Altformat: zwei Seiten mit beiden Quellenlinks, Prognosebereich und identischer Wiederholungsausgabe.
- Historische Neuauflagen in [reports](../reports) mit Suffix `V2_Vergleich`: Lechtal 5, Rein 5, Rubihorn 5 und Allgäu/Tannheimer Tal 6 Seiten. Alle Seiten gerendert und gesichtet, 68 Linkziele gegen die Eingaben, 16 HS-Beschriftungen und 2.362 Zeit-Wert-Paare der Diagramme gegen die verwendeten Daten geprüft. Das ist kein Verfügbarkeitstest aller externen Links.
- Datengrundlage: Stand der Vorberichte vom 29.12., historischer Stationsabruf und DWD-Bodenanalyse 29.12., 00 UTC nachträglich ergänzt. Rubihorn: nur ab 28.12. erneut abrufbare Messreihe. Warnungen und Prognosen aus den damaligen PDFs, nicht durch aktuelle Ausgaben ersetzt. Keine vollständige unabhängige Archiv- oder Geländelayerprüfung.
- Getrennter Live-Test am 30.12.: LWD Bayern, Messreihe Koblat sowie gültige CAAML-Ausgabe mit getrennten Regionen DE-BY-11 und DE-BY-12 abrufbar. Die vier Beispiele prüfen die fachliche Anwendung und den Export, keinen automatisierten Mehragentenlauf.
- Offen: tatsächliche Rollenübergabe und unabhängiger Review in einer neuen Codex-Sitzung. Fachliche Grenzen bleiben u. a. die nicht verifizierte DAV-Originalvorlage des Analysers sowie fehlende belastbare Übertragungen von Luftfrost auf Wurzelfestigkeit und von Messfeldhöhe auf Wandfüllung. Siehe [Lawinen- und Skifragen](../knowledge/research/ski_research_gaps.md), [Meteorologie](../knowledge/research/met_research_gaps.md) und [Eis](../knowledge/research/ice_research_gaps.md).

## Vorversion · offline geprüft am 29.12.2026

- Alle 129 Ausgangsdateien des Stands 1.1 zugeordnet. 13 Skill-Köpfe als YAML gelesen, Namen und Zuordnung im Master geprüft. Projektkonfiguration als TOML gelesen.
- 1.289 relative Markdown-Dateiverweise auf vorhandene Zieldateien geprüft. Keine Prüfung externer Links oder einzelner Überschriften.
- 82 eindeutige Quellen und 19 Zuordnungslisten einschließlich all_optional. Alle referenzierten IDs vorhanden.
- 3.104 eindeutige Stationen. 1.079 Betreiberzuordnungen zu 1.078 vorhandenen Stationen.
- Lokale Abfragen für Bayern, Umgebung Oberstdorf mit und ohne Höhenvorgabe sowie leeres Suchgebiet geprüft.

Offen bleiben die automatische Skill-Erkennung, das Zusammenspiel in einer echten Codex-Sitzung, die Livezugriffe und das private Tourenbuch. Die automatische Freigabeprüfung blockierte den Codex-Erkennungstest wegen möglicher Übertragung lokaler Metadaten. Die Fachtexte wurden übernommen und nicht neu fachlich validiert.

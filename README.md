# AlpenBuddy Agent
Privater Recherche-Workspace für VS Code mit Codex · V2.4 Phase 1 · Stand 30.12.2026

## Start in drei Schritten
1. ZIP vollständig entpacken. In VS Code den Ordner **AlpenBuddy_Agent** öffnen, in dem [AGENTS.md](AGENTS.md) liegt. Die Unterordner .agents und .codex müssen vorhanden sein.
2. Projektinhalte prüfen, das Projekt bei Vertrauen in Codex als vertrauenswürdig zulassen und einen neuen lokalen Codex-Chat starten. [Projektkonfiguration](.codex/config.toml) fordert Live-Websuche an. Sie erweitert keine Rechte für direkte HTTP-Abrufe. Falls Webzugriff oder einzelne Schnittstellen eingeschränkt sind, muss die Antwort die betroffenen Lücken zeigen.
3. Erste Frage einfügen

> Wie sind die Skitourenbedingungen im Allgäu am kommenden Wochenende? Differenziere nach Teilgebiet, Höhe und Exposition. Zeige mir die Herleitung mit aktuellen Quellen.

Keine Datenimporte oder laufenden Dienste nötig. Für eine Kontrolle der Einrichtung siehe [Funktionstests](tests/Abnahme.md). Codex-Hilfe zu [Skills](https://developers.openai.com/codex/skills/) und [Konfiguration](https://developers.openai.com/codex/config-basic/).

## Projektrollen
Bei Verhältnisanfragen folgt auf die kurze Antwort die Herleitung: Wettergeschichte, überprüfter Zustand, Prozess und praktische Folgen bis zum Rückweg. Auf Auswahlfragen folgt eine begründete fachliche Empfehlung, soweit der Vergleich trägt. Die persönliche Entscheidung bleibt beim Nutzer. [Abnahmefälle](tests/Abnahme.md) prüfen auch Stationswahl, Diagramme und Folgeexporte.

Der Generalist ist der Hauptagent. Er klärt den Auftrag, koordiniert die zuständigen Fachrollen und prüft am Ende, ob die Antwort alle Teilfragen erfüllt. Die [Projektkonfiguration](.codex/config.toml) sieht höchstens drei gleichzeitige Unteragenten vor. Acht Projektrollen erben die Modellwahl des Hauptagenten. Für den Reviewer ist `gpt-6.2-sol` mit `high` konfiguriert.

| Projektrolle | Zuständigkeit |
|---|---|
| [`ski_touring_expert`](.codex/agents/ski_touring_expert.toml) | Skitouren im Gebiet und auf konkreten Routen |
| [`ice_climbing_expert`](.codex/agents/ice_climbing_expert.toml) | Wasserfalleis und gezielte Eiszuarbeit für Mixed |
| [`mixed_expert`](.codex/agents/mixed_expert.toml) | Wintermixed und Grasfrost |
| [`rock_climbing_expert`](.codex/agents/rock_climbing_expert.toml) | Alpines Felsklettern und Abtrocknung |
| [`firn_hochtouren_expert`](.codex/agents/firn_hochtouren_expert.toml) | Firn, Nordwände, Gletscher und Hochtouren |
| [`meteorology_expert`](.codex/agents/meteorology_expert.toml) | Wetterbefund bei jeder aktuellen oder zukünftigen Verhältnisanalyse |
| [`snow_avalanche_expert`](.codex/agents/snow_avalanche_expert.toml) | Schneeprozesse und Lawinenlage bei Skitouren sowie bei Schnee- oder Lawinenrelevanz |
| [`critical_reviewer`](.codex/agents/critical_reviewer.toml) | Unabhängige fachliche Gegenprüfung |
| [`alpine_reporter`](.codex/agents/alpine_reporter.toml) | PDF aus der geprüften Fachsynthese und technische Abnahme |

Die führende Fachrolle verantwortet ihre Recherche und die Synthese. Bei einer direkten Wetter- oder Schnee-/Lawinenfrage führt die entsprechende Querschnittsrolle. Die [Steuerung](AGENTS.md) regelt die Übergaben und Audits.

Im Codex-Chat lassen sich Skills auch ausdrücklich mit `$` auswählen. Auf Netzlaufwerken kann die Sandbox den direkten Dateizugriff blockieren, obwohl Codex die Skills erkennt. Die explizite Auswahl lädt die Skill-Anleitungen über Codex. Verlinkte Kapitel und Kataloge benötigen weiterhin Leserechte. Live-Websuche und direkte HTTPS-Abfragen haben getrennte Zugriffsregeln.

## Tourenbuch bei Bedarf
Der lokale Eintrag unterstützt auch einen Parquet-Tourenkatalog. Der [Routenskill](.agents/skills/tour-analysis/SKILL.md) liest über `pyarrow` zunächst nur Suchfelder aktiver Touren und vertieft passende Varianten. Die Katalogdaten bleiben am ursprünglichen Speicherort. Für die bestehende Stationssuche ist `pyarrow` nicht erforderlich.

Einmalig [tourenbuch.json](config/tourenbuch.json) als **tourenbuch.local.json** im selben Ordner kopieren. In der Kopie das leere Feld durch deine URL oder deinen Pfad ersetzen. Alternativ einen Link nur für die einzelne Frage einfügen.

    {"tourenbuch": "D:/Berge/tourenbuch.html"}

Unter Windows funktionieren Schrägstriche im JSON ohne Verdopplung. Keine Kennwörter oder Zugriffstoken eintragen. Das lokale Feld ist vom Git-Tracking ausgenommen. Ein lokaler Pfad setzt Leserechte voraus. Ein Link allein genügt nur bei zugänglichen Inhalten. Für ausschließlich im Browser gespeicherte Daten einen lesbaren Auszug oder Export verwenden. Bei einem Cloudmodell können gelesene Inhalte in den Modellkontext gelangen. Nur erforderliche Tourendaten bereitstellen.

## Was wo liegt
- Die [Steuerung](AGENTS.md) ordnet die 13 Skills zu. Der [Tourenskill](.agents/skills/tour-analysis/SKILL.md) deckt auch offene Gebiets- und Tourensuche ab. Die [Recherche](.agents/skills/alpine-research/SKILL.md) übergibt Befunde und temporäre Messreihen für Synthese, [Gegenprüfung](.agents/skills/critical-review/SKILL.md) und Folgeexport.
- „Erstelle einen Bericht“ oder „Mach daraus einen Report“ genügt für einen [PDF-Bericht](.agents/skills/alpine-report/SKILL.md). [Exportformat V2](.agents/skills/alpine-report/FORMAT.md): Python ab 3.9 und ReportLab, lokale Kartenbilder, geordnete Kapitel und automatische Seitenumbrüche. Alte Eingaben mit `pages` bleiben lesbar. [Prüfstand](tests/Pruefstand.md) und [Abnahme](tests/Abnahme.md).
- knowledge enthält die Fachtexte. Die ursprünglichen Einführungen stehen unter docs. [Herkunft](sources/README.md) beschreibt den übernommenen Paketstand. Alte Installationshinweise gelten nur für das Ausgangspaket.
- [Quellenreferenz](sources/AlpenBuddy_Quellenreferenz_2026-12-29.md) erklärt die Recherche. Das [Register](sources/AlpenBuddy_Quellenregister_2026-12-29.json) enthält Zugänge und regionale Auswahl. Die [Stationsdaten](stations/README.md) sind ein historischer Suchindex.
- [Kataloghilfe](tools/katalog.py) arbeitet optional mit Python 3.9+ ohne Zusatzpakete und ohne Internet. Mit --punkt werden räumlich nächste Kandidaten ausgegeben. Mit --hoehe zählt im Suchradius zuerst die Höhendifferenz, danach die Entfernung. Beide Sichten vergleichen. Beispielaufrufe stehen im Rechercheskill.

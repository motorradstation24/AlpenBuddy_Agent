# AlpenBuddy Agent
Privater Recherche-Workspace für VS Code mit Codex · V2 · Stand 30.12.2026

## Start in drei Schritten
1. ZIP vollständig entpacken. In VS Code den Ordner **AlpenBuddy_Agent** öffnen, in dem [AGENTS.md](AGENTS.md) liegt. Die Unterordner .agents und .codex müssen vorhanden sein.
2. Projektinhalte prüfen, das Projekt bei Vertrauen in Codex als vertrauenswürdig zulassen und einen neuen lokalen Codex-Chat starten. [Projektkonfiguration](.codex/config.toml) fordert Live-Websuche an. Sie erweitert keine Rechte für direkte HTTP-Abrufe. Falls Webzugriff oder einzelne Schnittstellen eingeschränkt sind, muss die Antwort die betroffenen Lücken zeigen.
3. Erste Frage einfügen

> Wie sind die Skitourenbedingungen im Allgäu am kommenden Wochenende? Differenziere nach Teilgebiet, Höhe und Exposition. Zeige mir die Herleitung mit aktuellen Quellen.

Keine Datenimporte oder laufenden Dienste nötig. Für eine Kontrolle der Einrichtung siehe [Funktionstests](tests/Abnahme.md). Codex-Hilfe zu [Skills](https://developers.openai.com/codex/skills/) und [Konfiguration](https://developers.openai.com/codex/config-basic/).

## Projektrollen
Bei Verhältnisanfragen folgt auf die kurze Antwort die Herleitung: Wettergeschichte, überprüfter Zustand, Prozess und praktische Folgen bis zum Rückweg. Auf Auswahlfragen folgt eine begründete fachliche Empfehlung, soweit der Vergleich trägt. Die persönliche Entscheidung bleibt beim Nutzer. [Abnahmefälle](tests/Abnahme.md) prüfen auch Stationswahl, Diagramme und Folgeexporte.

Ab einem neuen Chat gelten die [Projektvorgaben](.codex/config.toml). Der Master bearbeitet einfache Fragen selbst. Bei komplexen Fragen können innerhalb des konfigurierten Limits mehrere Recherchepakete parallel laufen. Ein Expert führt sie zusammen, der Reviewer prüft die Herleitung unabhängig. Die technische PDF-Abnahme übernimmt der Master. Codex liest die Rollen aus [.codex/agents](.codex/agents).

| Rolle | Modell | Reasoning | Einsatz |
|---|---|---|---|
| Master | `gpt-6.3-astra` | `high` | Recherche planen, Zielkonflikte abwägen und Ergebnisse zusammenführen |
| `alpine_researcher` | `gpt-6.2-sol` | `medium` | Viele gezielte Werkzeugaufrufe und Quellenvergleiche zügig erledigen |
| `alpine_expert` | `gpt-6.3-astra` | `high` | Wechselwirkungen von Wetter, Schnee und Gelände beurteilen |
| `critical_reviewer` | `gpt-6.2-sol` | `high` | Mit einem zweiten Modell gezielt nach Gegenbelegen und unzulässigen Übertragungen suchen |

Im Codex-Chat lassen sich Skills auch ausdrücklich mit `$` auswählen. Auf Netzlaufwerken kann die Sandbox den direkten Dateizugriff blockieren, obwohl Codex die Skills erkennt. Die explizite Auswahl lädt die Skill-Anleitungen über Codex. Verlinkte Kapitel und Kataloge benötigen weiterhin Leserechte. Live-Websuche und direkte HTTPS-Abfragen haben getrennte Zugriffsregeln.

## Tourenbuch bei Bedarf
Der lokale Eintrag unterstützt auch einen Parquet-Tourenkatalog. Der [Routenskill](.agents/skills/tour-analysis/SKILL.md) liest über `pyarrow` zunächst nur Suchfelder aktiver Touren und vertieft passende Varianten. Die Katalogdaten bleiben am ursprünglichen Speicherort. Für die bestehende Stationssuche ist `pyarrow` nicht erforderlich.

Einmalig [tourenbuch.json](config/tourenbuch.json) als **tourenbuch.local.json** im selben Ordner kopieren. In der Kopie das leere Feld durch deine URL oder deinen Pfad ersetzen. Alternativ einen Link nur für die einzelne Frage einfügen.

    {"tourenbuch": "D:/Berge/tourenbuch.html"}

Unter Windows funktionieren Schrägstriche im JSON ohne Verdopplung. Keine Kennwörter oder Zugriffstoken eintragen. Das lokale Feld ist vom Git-Tracking ausgenommen. Ein lokaler Pfad setzt Leserechte voraus. Ein Link allein genügt nur bei zugänglichen Inhalten. Für ausschließlich im Browser gespeicherte Daten einen lesbaren Auszug oder Export verwenden. Bei einem Cloudmodell können gelesene Inhalte in den Modellkontext gelangen. Nur erforderliche Tourendaten bereitstellen.

## Was wo liegt
- [Steuerung](AGENTS.md) bestimmt Auswahl und Reihenfolge der 14 Skills. Die [Recherche](.agents/skills/alpine-research/SKILL.md) liefert kompakte Befunde mit Verweisen auf temporäre Reihen für Synthese, [Gegenprüfung](.agents/skills/critical-review/SKILL.md) und Folgeexport. Keine dauerhafte Messdatenablage.
- „Erstelle einen Bericht“ oder „Mach daraus einen Report“ genügt für einen [PDF-Bericht](.agents/skills/alpine-report/SKILL.md). [Exportformat V2](.agents/skills/alpine-report/FORMAT.md): Python ab 3.9 und ReportLab, lokale Kartenbilder, geordnete Kapitel und automatische Seitenumbrüche. Alte Eingaben mit `pages` bleiben lesbar. [Prüfstand](tests/Pruefstand.md) und [Abnahme](tests/Abnahme.md).
- knowledge enthält die Fachtexte. Die ursprünglichen Einführungen stehen unter docs. [Herkunft](sources/README.md) beschreibt den übernommenen Paketstand. Alte Installationshinweise gelten nur für das Ausgangspaket.
- [Quellenreferenz](sources/AlpenBuddy_Quellenreferenz_2026-12-29.md) erklärt die Recherche. Das [Register](sources/AlpenBuddy_Quellenregister_2026-12-29.json) enthält Zugänge und regionale Auswahl. Die [Stationsdaten](stations/README.md) sind ein historischer Suchindex.
- [Kataloghilfe](tools/katalog.py) arbeitet optional mit Python 3.9+ ohne Zusatzpakete und ohne Internet. Mit --punkt werden räumlich nächste Kandidaten ausgegeben. Mit --hoehe zählt im Suchradius zuerst die Höhendifferenz, danach die Entfernung. Beide Sichten vergleichen. Beispielaufrufe stehen im Rechercheskill.

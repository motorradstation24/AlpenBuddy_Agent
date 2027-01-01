"""Lokale Übergabe vom Fachbefund an den V2-Renderer. Kein Netz, kein Archiv."""
from hashlib import sha256
import json
from pathlib import Path
import re
from urllib.parse import urlsplit


HEADERS = ("question", "area", "target", "as_of", "summary")
GRAPHICS = {"station_map", "synoptic_map", "series", "intervals", "sectors"}


def read(path, hashes=None):
    raw = path.read_bytes()
    if hashes is not None:
        hashes[path.name] = sha256(raw).hexdigest()
    return json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique)


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Doppelter JSON-Schlüssel, Befund-IDs prüfen")
    return result


def require(ok, message):
    if not ok:
        raise ValueError(message)


def local(folder, name):
    require(Path(name).name == name and ":" not in name, f"Kein lokaler Dateiname: {name}")
    path = folder / name
    require(not path.is_symlink(),
            f"Nur lokale Dateien im Laufordner zulässig: {name}")
    require(path.is_file() and path.stat().st_size, f"Fehlende Übergabe: {name}")
    return path


def has_text(value):
    return isinstance(value, str) and bool(value.strip())


def check_sources(sources, key):
    require(isinstance(sources, list) and sources, f"{key}: Quellen fehlen")
    for source in sources:
        url = urlsplit(source["url"])
        require(url.scheme in ("https", "http") and url.hostname and not url.username
                and not url.password and has_text(source.get("text")), f"{key}: Quelle prüfen")


def collect(folder, validate, weather_only=False):
    """Prüft bei der Wetterübergabe nur die Reihen, zum Abschluss das gesamte Soll."""
    assets, entries = {}, {}
    plan = read(local(folder, "lauf.json"), assets)
    weather = plan.get("wetter")
    require(isinstance(weather, dict) and has_text(weather.get("lage")),
            "Wetterlage fehlt oder ist unstrukturiert")
    phases = weather.get("phasen")
    require(isinstance(phases, dict) and phases and all(
        key.strip() and has_text(value) for key, value in phases.items()),
        "Wetterverlauf nach Zeitabschnitten fehlt")
    check_sources(weather.get("quellen"), "Wetter")
    wanted = plan["soll"]
    gaps = plan.get("offen", {})
    require(isinstance(wanted, dict) and isinstance(gaps, dict)
            and gaps.keys() <= wanted.keys(), "Soll-Liste oder offene Punkte prüfen")
    if not weather_only:
        for key in HEADERS:
            require(has_text(plan.get(key)), f"{key} fehlt")
        answers = plan["antworten"]
        require(isinstance(answers, dict) and answers and all(
            q.strip() and has_text(a) for q, a in answers.items()),
            "Teilfrage ohne Ergebnis oder konkrete Auswirkung")
        for kind in ("station_map", "synoptic_map"):
            require(list(wanted.values()).count(kind) == 1, f"{kind} einmal einordnen")
    series = {}
    files = {p.name for p in folder.glob("*.beleg.json")}
    for key, kind in wanted.items():
        require(re.fullmatch(r"[a-zA-Z0-9_-]+", key), f"Ungültige ID: {key}")
        require(kind in GRAPHICS, f"{key}: unbekannter Grafiktyp")
        if kind in ("series", "intervals"):
            series[key] = (kind, gaps.get(key) if key in gaps else None)
        elif weather_only:
            continue
        if key in gaps:
            require(isinstance(gaps[key], str) and gaps[key].strip(), f"{key}: Grund fehlt")
            continue
        name = f"{key}.beleg.json"
        entry = entries[key] = read(local(folder, name), assets)
        files.discard(name)
        block = entry["block"]
        require(GRAPHICS.intersection(block) == {kind},
                f"{key}: erwartet {kind}, kein Ersatz durch Text oder Extremwerte")
        require(entry.get("kapitel") in ("history", "weather", "hazards", "activity", "map"),
                f"{key}: Zielkapitel fehlt")
        require((entry["kapitel"] == "map") == (kind == "station_map")
                and (kind != "synoptic_map" or entry["kapitel"] == "weather"),
                f"{key}: falsches Kartenkapitel")
        require(has_text(block.get("caption")), f"{key}: Bildaussage fehlt")
        check_sources(entry.get("quellen"), key)
        if key in series:
            series[key] = (kind, assets[name])
        if kind == "series":
            require(isinstance(block["series"], list), f"{key}: Reihenliste fehlt")
            for row in block["series"]:
                require(row.get("station_id") and type(row.get("step_min")) in (int, float),
                        f"{key}: Station oder Messraster fehlt")
        if kind.endswith("_map"):
            image = local(folder, block[kind])
            require(entry.get("lizenz", "").strip(), f"{key}: Lizenz fehlt")
            require(kind != "station_map" or block.get("stations"), f"{key}: Stationen fehlen")
            assets[image.name] = sha256(image.read_bytes()).hexdigest()
            block[kind] = str(image.resolve())
        try:
            validate(block)
        except (ValueError, KeyError, TypeError, OSError) as exc:
            raise ValueError(f"{key}: {exc}") from exc
    # Die Fachrolle erhält diese Kennung zusammen mit Befund und Mess-/Prognosereihen.
    # Reihenfolge der Phasen ist Teil der Darstellung. Sonstige Felder bleiben editierbar.
    payload = [plan["area"], plan["target"], weather, sorted(series.items())]
    token = sha256(json.dumps(payload, ensure_ascii=False).encode()).hexdigest()[:16]
    if weather_only:
        print(token)
        return
    require(not files, f"Übergebene Daten übergangen: {sorted(files)}")
    impact = plan.get("wirkung")
    require(isinstance(impact, dict) and has_text(impact.get("text")),
            "Fachliche Auswirkung der Wetterlage fehlt")
    require(impact.get("stand") == token,
            "Wetterstand fehlt oder Datenstand geändert. Betroffene Fachurteile erneut abgleichen.")
    return plan, assets, entries


def analysis_version(folder=None, *, historical=False):
    """Ein alter Lauf darf nie den heutigen Stand als Analyseversion bekommen."""
    root = Path(__file__).resolve().parents[4]
    tag = re.match(r"AB-\d{8}-\d{2}(?!\d)", folder.resolve().name) if folder else None
    try:
        if tag:
            change = (root / "changes" / (tag[0] + ".md")).read_text(encoding="utf-8-sig")
            package = re.search(r"\*\*(?:Paket|Basis)\*\*\s+([\w.-]+)", change)
            if package:
                return f"{package[1]} · {tag[0]}"
        elif not historical:
            rules = (root / "AGENTS.md").read_text(encoding="utf-8-sig")
            version = re.search(r"^# AlpenBuddy\s+([\w.-]+)", rules)
            current = re.search(r"\*\*Aktueller Änderungsstand\*\*\s+\[(AB-\d{8}-\d{2})\]", rules)
            if version and current:
                return f"{version[1]} · {current[1]}"
    except (OSError, UnicodeError):
        pass
    return tag[0] if tag else "Analysestand unbekannt"


def freeze(folder, validate):
    plan, hashes, _ = collect(folder, validate)
    with (folder / "stand.json").open("x", encoding="utf-8") as file:
        json.dump({**hashes, "alpenbuddy_version": analysis_version(folder)}, file,
                  indent=2, sort_keys=True)
    print("Geprüft:", ", ".join(sorted(hashes)))
    for key, reason in plan.get("offen", {}).items():
        print(f"Offen {key}: {reason}")


def assemble(folder, report, validate):
    """Fügt die geprüften V2-Blöcke ein, bevor der Renderer den Umbruch berechnet."""
    hashes = read(local(folder, "stand.json"))
    version = hashes.pop("alpenbuddy_version", None)
    plan, current, entries = collect(folder, validate)
    require(hashes == current, "Datenstand geändert. Ursprünglichen Stand wiederherstellen.")
    report["alpenbuddy_version"] = version or analysis_version(folder, historical=True)
    for key in HEADERS:
        require(report.get(key, plan[key]) == plan[key], f"{key} weicht vom geprüften Stand ab")
        report[key] = plan[key]
    require(not {"pages", "map", "map_note", "synoptic_note"}.intersection(report),
            "Karten und Ersatzhinweise kommen aus dem geprüften Lauf")
    for chapter in ("weather", "history", "activity", "hazards", "comparison", "conclusion", "sources"):
        for block in report.get(chapter, []):
            require(not GRAPHICS.intersection(block),
                    "Grafiken ausschließlich aus dem geprüften Lauf übernehmen")
    require("weather" not in report, "Wetterkapitel kommt aus dem geprüften Lauf")
    weather = plan["wetter"]
    report["weather"] = [{"text": weather["lage"]}]
    for period, forecast in weather["phasen"].items():
        report["weather"].append({"text": f"{period} | {forecast}"})
    report["weather"].append({"lead": plan["wirkung"]["text"]})
    for source in weather["quellen"]:
        if source not in report.setdefault("sources", []):
            report["sources"].append(source)
    for key, kind in plan["soll"].items():
        if key in plan.get("offen", {}):
            note = plan["offen"][key]
            if kind == "station_map":
                report["map_note"] = note
            elif kind == "synoptic_map":
                report["sources"].append({"text": note})
            else:
                chapter = "hazards" if kind == "sectors" else "history"
                report.setdefault(chapter, []).append({"text": note})
            print(f"Offen {key}: {note}")
            continue
        entry = entries[key]
        block = entry["block"]
        if kind == "station_map":
            report["map"] = block
        else:
            report.setdefault(entry["kapitel"], []).append(block)
        for source in entry["quellen"]:
            if source not in report.setdefault("sources", []):
                report["sources"].append(source)
        print(f"{key} -> {entry['kapitel']}: {block.get('title', kind)}")
    return report

"""Lokale Suche ohne Netzwerk und ohne historische Messwerte. Python 3.9+."""
import argparse
import csv
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ST = ROOT / "stations"

def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

def distance(a,b,c,d):
    x,y,u,v = map(math.radians,(a,b,c,d))
    h = math.sin((u-x)/2)**2 + math.cos(x)*math.cos(u)*math.sin((v-y)/2)**2
    return 12742 * math.asin(math.sqrt(min(1,h)))

def stations(point,height,radius,limit):
    with (ST / "independent_provider_access.csv").open(encoding="utf-8-sig",newline="") as stream:
        providers = {}
        for row in csv.DictReader(stream):
            providers.setdefault(row["alpinemeteo_id"],[]).append({
                k:row[k] for k in ("provider","provider_station_id","distance_m","latest_url","history_url","provider_docs")})
    entries = []
    for row in read(ST / "stations.json"):
        lat,lon,z = (row[k] for k in ("latitude","longitude","elevation_m"))
        if lat is None or lon is None:
            continue
        km = distance(*point,lat,lon)
        if km > radius:
            continue
        item = {k:row[k] for k in ("station_id","station_name","latitude","longitude","elevation_m")}
        item["km"] = round(km,2)
        item["betreiber"] = providers.get(row["station_id"],[])
        entries.append(item)
    def key(item):
        z = item["elevation_m"]
        return (0 if height is None else abs(z-height) if z is not None else math.inf,item["km"])
    return sorted(entries,key=key)[:limit]

def main():
    j = read(next((ROOT/"sources").glob("*register*.json")))
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--region",choices=j["region_routing"])
    g.add_argument("--punkt",type=float,nargs=2,metavar=("BREITE","LAENGE"))
    p.add_argument("--hoehe",type=float,help="Zielhöhe m, sortiert zuerst nach Höhendifferenz")
    p.add_argument("--radius",type=float,default=30,help="km")
    p.add_argument("--limit",type=int,default=6)
    a = p.parse_args()
    if a.region:
        idx = {s["id"]:s for s in j["sources"]}
        result = [idx[i] for i in j["region_routing"][a.region]]
    else:
        if not (abs(a.punkt[0])<=90 and abs(a.punkt[1])<=180 and a.radius>0 and a.limit>0):
            p.error("Koordinaten, Radius oder Limit prüfen")
        result = stations(a.punkt,a.hoehe,a.radius,a.limit)
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()

import json
from pathlib import Path

GROUPS = {
 "train-live": ["railway", "stations", "administrative"],
 "navigator": ["railway", "roads", "stations", "administrative", "terrain"],
 "hidraulica": ["terrain", "land-cover", "hydrography", "basins", "roads", "railway"],
 "mobilis-leiria": ["roads", "administrative"]
}
def build(sources):
    return {"schemaVersion":1,"consumers":{name:[{"id":s["id"],"kind":s["kind"],"status":s["status"],"region":s.get("region","unknown"),"offlineAvailable":False} for s in sources if s["kind"] in kinds] for name,kinds in GROUPS.items()}}
if __name__ == "__main__":
    sources=json.loads(Path("catalog/national-sources.json").read_text())["sources"]
    out=Path("dist/consumer-catalog.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(build(sources),indent=2))

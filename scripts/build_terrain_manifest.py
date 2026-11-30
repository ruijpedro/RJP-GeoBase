"""Build an offline manifest for locally acquired, licensed GeoTIFF terrain tiles.

No download or redistribution is performed. A manifest is an index, not proof of
territorial coverage or engineering suitability.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def build(root, records, catalog):
    import rasterio
    from rasterio.warp import transform_bounds
    root = Path(root).resolve()
    sources = {s["id"]: s for s in catalog["sources"]}
    entries = []
    seen = set()
    for r in records:
        src = sources[r["sourceId"]]
        if src["kind"] != "terrain":
            raise ValueError("Only terrain raster sources accepted")
        if not r.get("license") or not r.get("licenseEvidence") or not r.get("verticalDatum") or not r.get("edition"):
            raise ValueError("License, evidence, edition and vertical datum required")
        if src["license"] and r["license"] != src["license"]:
            raise ValueError("License conflicts with catalogue")
        if r.get("redistributionAllowed") is not True:
            raise ValueError("Redistribution not confirmed")
        p = (root / r["path"]).resolve()
        relative = p.relative_to(root).as_posix()
        if relative in seen or p.suffix.lower() not in (".tif", ".tiff"):
            raise ValueError("Duplicate or invalid raster: " + relative)
        seen.add(relative)
        with rasterio.open(p) as ds:
            if ds.driver != "GTiff" or not ds.crs or not ds.crs.is_projected or ds.count != 1 or min(ds.width, ds.height) <= 0:
                raise ValueError("Expected georeferenced, projected single-band GeoTIFF: " + relative)
            if ds.crs.linear_units.lower() not in ("metre", "meter", "metres", "meters", "m"):
                raise ValueError("Expected metric horizontal CRS")
            res = [float(x) for x in ds.res]
            if not all(math.isfinite(x) and x > 0 for x in res):
                raise ValueError("Invalid resolution")
            if src.get("resolutionM") and any(abs(x - src["resolutionM"]) > 0.02 * src["resolutionM"] for x in res):
                raise ValueError("Resolution differs from catalogue: " + relative)
            bbox = list(transform_bounds(ds.crs, "EPSG:4326", *ds.bounds, densify_pts=21))
            if not all(math.isfinite(x) for x in bbox) or not (-180 <= bbox[0] < bbox[2] <= 180 and -90 <= bbox[1] < bbox[3] <= 90):
                raise ValueError("Invalid geographic extent")
            nodata = ds.nodata
            if nodata is not None and not math.isfinite(nodata):
                nodata = str(nodata)
            entries.append(dict(path=relative, sourceId=src["id"], region=src["region"], provider=src["provider"], license=r["license"], licenseEvidence=r["licenseEvidence"], edition=r["edition"], verticalDatum=r["verticalDatum"], crs=ds.crs.to_string(), bboxWgs84=bbox, resolutionM=res, nodata=nodata, width=ds.width, height=ds.height, bytes=p.stat().st_size, sha256=sha256(p), use="screening-only" if max(res)>2 else "requires-field-validation"))
    return {"schemaVersion":1, "coverageVerified":False, "regions":{reg:{"tileCount":sum(e["region"]==reg for e in entries),"complete":False} for reg in catalog["regions"]}, "tiles":sorted(entries,key=lambda e:e["path"])}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", required=True, type=Path)
    p.add_argument("--records", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    p.add_argument("--catalog", type=Path, default=Path(__file__).resolve().parents[1]/"catalog/national-sources.json")
    args = p.parse_args()
    catalog = json.loads(args.catalog.read_text(encoding="utf-8"))
    records = json.loads(args.records.read_text(encoding="utf-8"))
    if not records:
        raise ValueError("No terrain tiles supplied")
    manifest = build(args.root, records, catalog)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(manifest, indent=2, ensure_ascii=False, allow_nan=False)+"\n",encoding="utf-8")

if __name__ == "__main__":
    main()

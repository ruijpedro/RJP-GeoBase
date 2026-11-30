// Select licensed local tiles by WGS84 point; bounds are candidates, not a valid-pixel guarantee.
export function terrainCandidates(manifest, lon, lat, {maxResolutionM = Infinity, region} = {}) {
  if (manifest?.schemaVersion !== 1 || !Array.isArray(manifest.tiles)) throw new Error("Invalid GeoBase manifest");
  if (!Number.isFinite(lon) || !Number.isFinite(lat) || Math.abs(lon)>180 || Math.abs(lat)>90) throw new RangeError("Invalid WGS84 point");
  return manifest.tiles.filter(t => {
    const b=t.bboxWgs84, res=t.resolutionM;
    return (!region || t.region===region) && Array.isArray(b) && b.length===4 && b.every(Number.isFinite) &&
      Array.isArray(res) && res.length===2 && res.every(v=>Number.isFinite(v)&&v>0) &&
      Math.max(...res)<=maxResolutionM && lon>=b[0] && lon<=b[2] && lat>=b[1] && lat<=b[3];
  }).sort((a,b)=>Math.max(...a.resolutionM)-Math.max(...b.resolutionM)||a.path.localeCompare(b.path));
}

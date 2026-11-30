import json
import tempfile
import unittest
from pathlib import Path
import numpy as np
import rasterio
from rasterio.transform import from_origin
from scripts.build_terrain_manifest import build
CAT=json.loads((Path(__file__).resolve().parents[1]/"catalog/national-sources.json").read_text())
class TerrainManifestTest(unittest.TestCase):
    def test_valid_tile_and_license_guard(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"test.tif"
            with rasterio.open(p,"w",driver="GTiff",height=10,width=10,count=1,dtype="float32",crs="EPSG:3763",transform=from_origin(0,0,2,2),nodata=-9999) as dst:
                dst.write(np.full((1,10,10),10,dtype="float32"))
            r=dict(path="test.tif",sourceId="dgt-mdt-2m",license="CC-BY-4.0",licenseEvidence="synthetic test",redistributionAllowed=True,edition="synthetic",verticalDatum="synthetic")
            result=build(d,[r],CAT)
            self.assertEqual(result["tiles"][0]["resolutionM"],[2,2])
            self.assertEqual(len(result["tiles"][0]["sha256"]),64)
            self.assertFalse(result["coverageVerified"])
            self.assertEqual(result["regions"]["PT-20"]["tileCount"],0)
            with self.assertRaises(ValueError):
                build(d,[dict(r,redistributionAllowed=False)],CAT)
            with self.assertRaises(ValueError):
                build(d,[dict(r,sourceId="dgt-mdt-050m")],CAT)
if __name__=="__main__":
    unittest.main()

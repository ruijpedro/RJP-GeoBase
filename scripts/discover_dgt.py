import json
from urllib.request import urlopen, Request
from pathlib import Path

URL = "https://ogcapi.dgterritorio.gov.pt/collections"
def main():
    with urlopen(Request(URL, headers={"Accept":"application/json"}), timeout=60) as response:
        payload = json.load(response)
    collections = payload.get("collections")
    if not isinstance(collections, list) or not collections:
        raise ValueError("No collections returned")
    out = Path("dist/dgt-catalog.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(collections, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(collections)} collections discovered; licence and coverage review required")

if __name__ == "__main__":
    main()

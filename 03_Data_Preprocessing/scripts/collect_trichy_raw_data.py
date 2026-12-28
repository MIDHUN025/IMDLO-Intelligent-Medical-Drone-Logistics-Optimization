"""Collect and archive raw geographical, health, elevation, and portal data
for Tiruchirappalli district, Tamil Nadu, India (Phase 2.1).

Preserves every raw downloaded artifact verbatim under:
    02_Datasets/Trichy_Geography/raw/
and logs complete source URLs, HTTP status codes, timestamps, and SHA-256
checksums in:
    02_Datasets/Trichy_Geography/raw/fetch_manifest.json

Rules:
- Read-only public GET/HEAD/Overpass queries only.
- Never bypass CAPTCHAs or authentication gates.
- Never fabricate missing records.
"""

from __future__ import annotations

import hashlib
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

import requests

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = PROJECT_ROOT / "02_Datasets" / "Trichy_Geography" / "raw"

HEADERS = {
    "User-Agent": "IMDLO-Academic-Research/1.0 (Tiruchirappalli medical drone logistics; Python requests)"
}

OVERPASS_ENDPOINTS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://lz4.overpass-api.de/api/interpreter",
]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def save_raw(filename: str, content: bytes) -> Dict[str, Any]:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    out_path = RAW_DIR / filename
    out_path.write_bytes(content)
    return {
        "saved_file": str(out_path.relative_to(PROJECT_ROOT)).replace("\\", "/"),
        "size_bytes": len(content),
        "sha256": sha256_bytes(content),
    }


def fetch_get(url: str, timeout: int = 25, params: Optional[Dict[str, Any]] = None, max_seconds: int = 35) -> Dict[str, Any]:
    record: Dict[str, Any] = {
        "url": url,
        "params": params,
        "retrieved_utc": utc_now_iso(),
        "ok": False,
        "status_code": None,
        "content_type": None,
        "error": None,
    }
    try:
        t0 = time.monotonic()
        with requests.get(url, headers=HEADERS, params=params, timeout=(10, timeout), stream=True) as resp:
            record["status_code"] = resp.status_code
            record["content_type"] = resp.headers.get("Content-Type")
            record["final_url"] = resp.url
            if resp.status_code == 200:
                chunks: List[bytes] = []
                for chunk in resp.iter_content(chunk_size=131072):
                    if chunk:
                        chunks.append(chunk)
                    if time.monotonic() - t0 > max_seconds:
                        raise TimeoutError(f"Exceeded total download budget ({max_seconds}s)")
                record["ok"] = True
                record["_bytes"] = b"".join(chunks)
            else:
                record["error"] = f"HTTP {resp.status_code}"
    except Exception as exc:
        record["error"] = f"{type(exc).__name__}: {exc}"
    return record


def fetch_overpass(query: str, label: str, timeout: int = 120) -> Dict[str, Any]:
    last_err = None
    for endpoint in OVERPASS_ENDPOINTS:
        try:
            resp = requests.post(
                endpoint,
                data={"data": query},
                headers=HEADERS,
                timeout=timeout,
            )
            if resp.status_code == 200 and resp.content.strip().startswith(b"{"):
                return {
                    "label": label,
                    "url": endpoint,
                    "retrieved_utc": utc_now_iso(),
                    "ok": True,
                    "status_code": resp.status_code,
                    "content_type": resp.headers.get("Content-Type"),
                    "_bytes": resp.content,
                }
            last_err = f"HTTP {resp.status_code} from {endpoint}"
        except Exception as exc:
            last_err = f"{type(exc).__name__} from {endpoint}: {exc}"
        time.sleep(2)
    return {
        "label": label,
        "url": OVERPASS_ENDPOINTS[0],
        "retrieved_utc": utc_now_iso(),
        "ok": False,
        "status_code": None,
        "error": last_err,
    }


def probe_head(url: str, timeout: int = 20) -> Dict[str, Any]:
    record: Dict[str, Any] = {
        "url": url,
        "retrieved_utc": utc_now_iso(),
        "ok": False,
        "status_code": None,
        "content_length": None,
        "last_modified": None,
        "error": None,
    }
    try:
        resp = requests.head(url, headers=HEADERS, timeout=timeout, allow_redirects=True)
        record["status_code"] = resp.status_code
        record["content_length"] = resp.headers.get("Content-Length")
        record["last_modified"] = resp.headers.get("Last-Modified")
        record["ok"] = resp.status_code == 200
        if not record["ok"]:
            record["error"] = f"HTTP {resp.status_code}"
    except Exception as exc:
        record["error"] = f"{type(exc).__name__}: {exc}"
    return record


def main() -> int:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    manifest: Dict[str, Any] = {
        "generated_utc": utc_now_iso(),
        "study_area": "Tiruchirappalli district, Tamil Nadu, India",
        "entries": [],
    }

    # 1. geoBoundaries ADM2 India (official authoritative open boundary repository)
    print("[1/6] Querying geoBoundaries IND ADM2 metadata + Nominatim polygon...", flush=True)
    gb_meta = fetch_get("https://www.geoboundaries.org/api/current/gbOpen/IND/ADM2/", timeout=15, max_seconds=20)
    if gb_meta["ok"]:
        meta_bytes = gb_meta.pop("_bytes")
        gb_meta.update(save_raw("geoboundaries_ind_adm2_meta.json", meta_bytes))
        manifest["entries"].append({"name": "geoboundaries_ind_adm2_meta", **gb_meta})
        meta_json = json.loads(meta_bytes.decode("utf-8"))
        gj_url = meta_json.get("simplifiedGeometryGeoJSON") or meta_json.get("gjDownloadURL")
        if gj_url:
            print(f"      Downloading geoBoundaries IND ADM2 simplified GeoJSON (max 35s)...", flush=True)
            gb_gj = fetch_get(gj_url, timeout=15, max_seconds=35)
            if gb_gj["ok"]:
                gj_bytes = gb_gj.pop("_bytes")
                all_gj = json.loads(gj_bytes.decode("utf-8"))
                matched = [
                    f for f in all_gj.get("features", [])
                    if "tiruchirappalli" in json.dumps(f.get("properties", {})).lower()
                    or "trichy" in json.dumps(f.get("properties", {})).lower()
                ]
                trichy_fc = {
                    "type": "FeatureCollection",
                    "metadata": {
                        "source": "geoBoundaries gbOpen IND ADM2",
                        "source_url": gj_url,
                        "boundaryLicense": meta_json.get("boundaryLicense"),
                        "boundarySource": meta_json.get("boundarySource"),
                        "boundaryYearRepresented": meta_json.get("boundaryYearRepresented"),
                        "matched_features": len(matched),
                    },
                    "features": matched,
                }
                trichy_bytes = json.dumps(trichy_fc, indent=2).encode("utf-8")
                gb_gj.update(save_raw("trichy_boundary_geoboundaries.geojson", trichy_bytes))
                gb_gj["matched_features"] = len(matched)
                print(f"      Matched {len(matched)} Tiruchirappalli feature(s) in geoBoundaries.", flush=True)
            else:
                print(f"      geoBoundaries GeoJSON download skipped/failed: {gb_gj.get('error')}", flush=True)
            manifest["entries"].append({"name": "trichy_boundary_geoboundaries", **gb_gj})
    else:
        manifest["entries"].append({"name": "geoboundaries_ind_adm2_meta", **gb_meta})

    # 1b. Nominatim official OSM administrative district GeoJSON (fast direct polygon)
    nom_rec = fetch_get(
        "https://nominatim.openstreetmap.org/search",
        timeout=20,
        params={
            "q": "Tiruchirappalli district, Tamil Nadu, India",
            "format": "geojson",
            "polygon_geojson": "1",
            "limit": "3",
        },
        max_seconds=25,
    )
    if nom_rec["ok"]:
        b = nom_rec.pop("_bytes")
        nom_rec.update(save_raw("trichy_boundary_nominatim.geojson", b))
        print(f"      Saved Nominatim Tiruchirappalli GeoJSON ({nom_rec['size_bytes']} bytes).", flush=True)
    else:
        print(f"      Nominatim boundary failed: {nom_rec.get('error')}", flush=True)
    manifest["entries"].append({"name": "trichy_boundary_nominatim", **nom_rec})

    # 2. OSM Overpass: Tiruchirappalli district & taluk boundaries
    print("[2/6] Querying OpenStreetMap Overpass for Tiruchirappalli district boundary...")
    q_boundary = """
    [out:json][timeout:90];
    (
      relation["boundary"="administrative"]["admin_level"="5"]["name"~"Tiruchirappalli",i](9.5,77.5,12.0,80.0);
    );
    out body;
    >;
    out skel qt;
    """
    osm_bnd = fetch_overpass(q_boundary, "osm_trichy_district_boundary")
    if osm_bnd["ok"]:
        b = osm_bnd.pop("_bytes")
        osm_bnd.update(save_raw("osm_trichy_district_boundary.json", b))
        print(f"      Saved OSM boundary ({osm_bnd['size_bytes']} bytes).")
    else:
        print(f"      OSM boundary failed: {osm_bnd.get('error')}")
    manifest["entries"].append(osm_bnd)
    time.sleep(2)

    # 3. OSM Overpass: Medical facilities, PHCs, CHCs, blood banks inside Tiruchirappalli
    print("[3/6] Querying OpenStreetMap Overpass for Tiruchirappalli medical facilities & blood banks...")
    q_health = """
    [out:json][timeout:120];
    area["boundary"="administrative"]["admin_level"="5"]["name"~"Tiruchirappalli",i]->.trichy;
    (
      nwr["amenity"="hospital"](area.trichy);
      nwr["healthcare"="hospital"](area.trichy);
      nwr["amenity"="clinic"](area.trichy);
      nwr["healthcare"="clinic"](area.trichy);
      nwr["healthcare"="centre"](area.trichy);
      nwr["healthcare"="blood_bank"](area.trichy);
      nwr["amenity"="blood_bank"](area.trichy);
      nwr["healthcare"="blood_donation"](area.trichy);
      nwr["name"~"Primary Health|PHC|Community Health|CHC|Government Hospital|Blood Bank|Blood Centre|Medical College",i](area.trichy);
    );
    out center tags;
    """
    osm_health = fetch_overpass(q_health, "osm_trichy_health_facilities")
    if osm_health["ok"]:
        b = osm_health.pop("_bytes")
        osm_health.update(save_raw("osm_trichy_health_facilities.json", b))
        parsed = json.loads(b.decode("utf-8"))
        osm_health["element_count"] = len(parsed.get("elements", []))
        print(f"      Saved {osm_health['element_count']} raw OSM health elements.")
    else:
        print(f"      OSM health query failed: {osm_health.get('error')}")
    manifest["entries"].append(osm_health)
    time.sleep(2)

    # 4. OSM Overpass: Airport (VOTR/TRZ), taluk/town centers, and key context
    print("[4/6] Querying OpenStreetMap Overpass for airport (VOTR/TRZ) & town/taluk centers...")
    q_context = """
    [out:json][timeout:90];
    area["boundary"="administrative"]["admin_level"="5"]["name"~"Tiruchirappalli",i]->.trichy;
    (
      nwr["aeroway"="aerodrome"](area.trichy);
      node["place"~"city|town"](area.trichy);
      relation["boundary"="administrative"]["admin_level"="6"](area.trichy);
    );
    out center tags;
    """
    osm_ctx = fetch_overpass(q_context, "osm_trichy_airport_and_towns")
    if osm_ctx["ok"]:
        b = osm_ctx.pop("_bytes")
        osm_ctx.update(save_raw("osm_trichy_airport_and_towns.json", b))
        parsed = json.loads(b.decode("utf-8"))
        osm_ctx["element_count"] = len(parsed.get("elements", []))
        print(f"      Saved {osm_ctx['element_count']} raw context elements.")
    else:
        print(f"      OSM context query failed: {osm_ctx.get('error')}")
    manifest["entries"].append(osm_ctx)

    # 5. Official government portals probe (read-only public GET; no auth/CAPTCHA bypass)
    print("[5/6] Probing official government portals (tiruchirappalli.nic.in, TNSACS, e-RaktKosh, TNGIS)...")
    gov_urls = [
        ("nic_trichy_hospitals_page", "https://tiruchirappalli.nic.in/public-utility-category/hospitals/"),
        ("nic_trichy_stat_handbook_page", "https://tiruchirappalli.nic.in/document-category/statistical-hand-book/"),
        ("tnsacs_blood_bank_page", "https://tnsacs.in/"),
        ("eraktkosh_portal_home", "https://eraktkosh.mohfw.gov.in/eRaktKosh/hissso/loginLogin"),
        ("tngis_portal_home", "https://tngis.tn.gov.in/"),
        ("digitalsky_portal_home", "https://digitalsky.dgca.gov.in/"),
    ]
    for name, url in gov_urls:
        rec = fetch_get(url, timeout=25)
        if rec["ok"]:
            b = rec.pop("_bytes")
            ext = "html" if "html" in (rec.get("content_type") or "").lower() else "txt"
            rec.update(save_raw(f"portal_{name}.{ext}", b))
            print(f"      [200 OK] {name} ({rec['size_bytes']} bytes)")
        else:
            print(f"      [UNAVAILABLE] {name}: {rec.get('error')}")
        manifest["entries"].append({"name": name, **rec})

    # 6. Copernicus DEM GLO-30 AWS Open Data tile HEAD verification + Open-Meteo Copernicus elevation sample
    print("[6/6] Verifying Copernicus DEM GLO-30 AWS S3 tile availability...", flush=True)
    tiles = ["N10_00_E078_00", "N10_00_E079_00", "N11_00_E078_00", "N11_00_E079_00"]
    for tile in tiles:
        url = f"https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_{tile}_DEM/Copernicus_DSM_COG_10_{tile}_DEM.tif"
        rec = probe_head(url, timeout=15)
        status_txt = f"200 OK ({rec['content_length']} bytes)" if rec["ok"] else rec.get("error")
        print(f"      Tile {tile}: {status_txt}", flush=True)
        manifest["entries"].append({"name": f"copernicus_dem_glo30_{tile}", **rec})

    # Sample Copernicus DEM elevation across Tiruchirappalli bounding grid via Open-Meteo Elevation API
    sample_lats = [10.45, 10.60, 10.76556, 10.80, 10.95, 11.10, 11.20, 10.60, 10.87, 11.15]
    sample_lons = [78.42, 78.42, 78.71500, 78.70, 78.70, 78.60, 78.60, 78.82, 78.82, 78.42]
    elev_url = "https://api.open-meteo.com/v1/elevation"
    elev_params = {
        "latitude": ",".join(str(x) for x in sample_lats),
        "longitude": ",".join(str(x) for x in sample_lons),
    }
    elev_rec = fetch_get(elev_url, timeout=20, params=elev_params)
    if elev_rec["ok"]:
        b = elev_rec.pop("_bytes")
        elev_rec.update(save_raw("copernicus_elevation_samples.json", b))
        print(f"      Saved Copernicus DEM elevation samples ({elev_rec['size_bytes']} bytes).", flush=True)
    else:
        print(f"      Elevation sample failed: {elev_rec.get('error')}", flush=True)
    manifest["entries"].append({"name": "open_meteo_copernicus_elevation_samples", **elev_rec})

    # Save manifest
    manifest_path = RAW_DIR / "fetch_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"\nSaved raw fetch manifest to: {manifest_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

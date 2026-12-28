"""Fetch and verify the original CMU DJI Matrice 100 flight dataset from
Carnegie Mellon University's KiltHub (Figshare) repository (Phase 2.2).

Official DOI: 10.1184/R1/12683453
Accompanying Scientific Data paper: 10.1038/s41597-021-00930-x

Preserves all downloaded files verbatim under:
    02_Datasets/CMU_Drone_Dataset/raw/
and writes provenance, SHA-256, and Figshare MD5 verification to:
    02_Datasets/CMU_Drone_Dataset/metadata/fetch_manifest.json

Usage:
    python 03_Data_Preprocessing/scripts/fetch_cmu_drone_dataset.py --metadata-only
    python 03_Data_Preprocessing/scripts/fetch_cmu_drone_dataset.py [--skip-rosbags]
"""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

import requests

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CMU_DIR = PROJECT_ROOT / "02_Datasets" / "CMU_Drone_Dataset"
RAW_DIR = CMU_DIR / "raw"
META_DIR = CMU_DIR / "metadata"

FIGSHARE_ARTICLE_ID = "12683453"
FIGSHARE_API_URL = f"https://api.figshare.com/v2/articles/{FIGSHARE_ARTICLE_ID}"
HEADERS = {
    "User-Agent": "IMDLO-Academic-Research/1.0 (CMU M100 Dataset Acquisition; Python requests)"
}


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def hash_file(path: Path) -> Dict[str, str]:
    h_sha256 = hashlib.sha256()
    h_md5 = hashlib.md5()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h_sha256.update(chunk)
            h_md5.update(chunk)
    return {
        "sha256": h_sha256.hexdigest().upper(),
        "md5": h_md5.hexdigest().lower(),
    }


def fetch_article_metadata() -> Dict[str, Any]:
    resp = requests.get(FIGSHARE_API_URL, headers=HEADERS, timeout=30)
    resp.raise_for_status()
    return resp.json()


def download_file_stream(url: str, dest: Path, expected_size: int = 0, max_retries: int = 6) -> None:
    tmp_path = dest.with_suffix(dest.suffix + ".part")
    for attempt in range(1, max_retries + 1):
        existing = tmp_path.stat().st_size if tmp_path.exists() else 0
        if expected_size > 0 and existing == expected_size:
            tmp_path.replace(dest)
            return
        req_headers = dict(HEADERS)
        mode = "wb"
        if existing > 0 and (expected_size == 0 or existing < expected_size):
            req_headers["Range"] = f"bytes={existing}-"
            mode = "ab"
        try:
            with requests.get(url, headers=req_headers, stream=True, timeout=(15, 60)) as resp:
                if resp.status_code == 200 and mode == "ab":
                    # Server ignored Range header; restart cleanly
                    mode = "wb"
                    existing = 0
                resp.raise_for_status()
                with tmp_path.open(mode) as out:
                    for chunk in resp.iter_content(chunk_size=512 * 1024):
                        if chunk:
                            out.write(chunk)
                            out.flush()
            final_sz = tmp_path.stat().st_size
            if expected_size == 0 or final_sz == expected_size:
                tmp_path.replace(dest)
                return
            print(f"       [RETRY {attempt}/{max_retries}] Incomplete size ({final_sz}/{expected_size} B); resuming...", flush=True)
        except Exception as exc:
            cur_sz = tmp_path.stat().st_size if tmp_path.exists() else 0
            print(f"       [RETRY {attempt}/{max_retries}] {type(exc).__name__} at {cur_sz}/{expected_size} B; resuming...", flush=True)
            if attempt == max_retries:
                raise
    raise RuntimeError(f"Failed to download {dest.name} after {max_retries} attempts")


def main() -> int:
    parser = argparse.ArgumentParser(description="Acquire CMU DJI Matrice 100 dataset from KiltHub.")
    parser.add_argument("--metadata-only", action="store_true", help="Inspect KiltHub metadata & file list without downloading data files.")
    parser.add_argument("--skip-rosbags", action="store_true", help="Skip multi-GB raw ROS bag archives if present, while downloading all CSV/tabular/metadata archives.")
    parser.add_argument("--max-file-mb", type=float, default=0.0, help="Optional max size threshold in MB (0 = no cap).")
    args = parser.parse_args()

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    META_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Querying KiltHub Figshare API: {FIGSHARE_API_URL}", flush=True)
    article = fetch_article_metadata()

    # Archive verbatim API metadata JSON in raw/
    meta_raw_path = RAW_DIR / "kilthub_article_12683453_metadata.json"
    meta_bytes = json.dumps(article, indent=2).encode("utf-8")
    meta_raw_path.write_bytes(meta_bytes)

    print(f"Title   : {article.get('title')}", flush=True)
    print(f"DOI     : {article.get('doi')}", flush=True)
    print(f"Version : {article.get('version')}", flush=True)
    lic = article.get("license") or {}
    print(f"License : {lic.get('name')} ({lic.get('url')})", flush=True)
    print(f"Created : {article.get('created_date')} | Modified: {article.get('modified_date')}", flush=True)
    print(f"Files ({len(article.get('files', []))}):", flush=True)

    files = sorted(article.get("files", []), key=lambda x: int(x.get("size", 0)))
    for f in files:
        size_mb = f.get("size", 0) / (1024 * 1024)
        print(f"  - {f.get('name')} | {size_mb:.2f} MB ({f.get('size')} B) | md5={f.get('computed_md5')} | url={f.get('download_url')}", flush=True)

    if args.metadata_only:
        return 0

    manifest_entries: List[Dict[str, Any]] = []
    meta_hashes = hash_file(meta_raw_path)
    manifest_entries.append({
        "name": meta_raw_path.name,
        "role": "repository_api_metadata",
        "download_url": FIGSHARE_API_URL,
        "retrieved_utc": utc_now_iso(),
        "status": "DOWNLOADED",
        "saved_file": str(meta_raw_path.relative_to(PROJECT_ROOT)).replace("\\", "/"),
        "size_bytes": meta_raw_path.stat().st_size,
        "sha256": meta_hashes["sha256"],
        "md5_local": meta_hashes["md5"],
        "md5_expected": None,
        "md5_match": None,
    })

    for f in files:
        fname = f["name"]
        fsize = int(f.get("size", 0))
        fsize_mb = fsize / (1024 * 1024)
        furl = f["download_url"]
        expected_md5 = (f.get("computed_md5") or f.get("supplied_md5") or "").lower() or None
        dest = RAW_DIR / fname

        is_rosbag = any(tok in fname.lower() for tok in ("rosbag", "raw_files", ".bag"))
        if args.skip_rosbags and is_rosbag:
            print(f"[SKIP] {fname} ({fsize_mb:.2f} MB) — skipped via --skip-rosbags", flush=True)
            manifest_entries.append({
                "name": fname,
                "role": "raw_rosbag_archive",
                "download_url": furl,
                "retrieved_utc": utc_now_iso(),
                "status": "SKIPPED_LARGE_ROSBAG",
                "saved_file": None,
                "size_bytes_expected": fsize,
                "md5_expected": expected_md5,
                "notes": "Skipped by flag; tabular CSV flight logs and parameters acquired instead.",
            })
            continue

        if args.max_file_mb > 0 and fsize_mb > args.max_file_mb:
            print(f"[SKIP] {fname} ({fsize_mb:.2f} MB) — exceeds --max-file-mb={args.max_file_mb}", flush=True)
            manifest_entries.append({
                "name": fname,
                "role": "deferred_large_archive",
                "download_url": furl,
                "retrieved_utc": utc_now_iso(),
                "status": "DEFERRED_SIZE_LIMIT",
                "saved_file": None,
                "size_bytes_expected": fsize,
                "md5_expected": expected_md5,
            })
            continue

        if dest.exists() and dest.stat().st_size == fsize:
            print(f"[KEEP] {fname} already present with exact size ({fsize} B); verifying hashes...", flush=True)
        else:
            print(f"[GET ] {fname} ({fsize_mb:.2f} MB)...", flush=True)
            download_file_stream(furl, dest, expected_size=fsize)

        hashes = hash_file(dest)
        md5_ok = (hashes["md5"] == expected_md5) if expected_md5 else None
        size_ok = dest.stat().st_size == fsize
        print(f"       Done: size_ok={size_ok} md5_match={md5_ok} sha256={hashes['sha256']}", flush=True)

        if not size_ok or (md5_ok is False):
            raise RuntimeError(
                f"Integrity verification FAILED for {fname}: "
                f"size_ok={size_ok}, md5_local={hashes['md5']}, md5_expected={expected_md5}"
            )

        manifest_entries.append({
            "name": fname,
            "figshare_file_id": f.get("id"),
            "download_url": furl,
            "retrieved_utc": utc_now_iso(),
            "status": "DOWNLOADED_AND_VERIFIED",
            "saved_file": str(dest.relative_to(PROJECT_ROOT)).replace("\\", "/"),
            "size_bytes": dest.stat().st_size,
            "size_bytes_expected": fsize,
            "size_match": size_ok,
            "sha256": hashes["sha256"],
            "md5_local": hashes["md5"],
            "md5_expected": expected_md5,
            "md5_match": md5_ok,
        })

    manifest = {
        "generated_utc": utc_now_iso(),
        "dataset_title": article.get("title"),
        "dataset_doi": article.get("doi"),
        "dataset_url": f"https://doi.org/{article.get('doi')}" if article.get("doi") else article.get("url_public_html"),
        "repository": "Carnegie Mellon University KiltHub (Figshare)",
        "figshare_article_id": FIGSHARE_ARTICLE_ID,
        "version": article.get("version"),
        "license_name": lic.get("name"),
        "license_url": lic.get("url"),
        "authors": [a.get("full_name") for a in article.get("authors", [])],
        "files": manifest_entries,
    }
    manifest_path = META_DIR / "fetch_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"\nSaved verified checksum manifest to: {manifest_path}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

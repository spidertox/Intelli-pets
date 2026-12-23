#!/usr/bin/env python3
"""Builds dist/<id>.zip packs and writes index.json for Intelli Pets."""
import argparse
import hashlib
import json
import os
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PETS_DIR = os.path.join(ROOT, "pets")
DIST_DIR = os.path.join(ROOT, "dist")
PREVIEWS_DIR = os.path.join(ROOT, "previews")


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def build_zip(pet_dir: str, out_zip: str) -> None:
    files = sorted(f for f in os.listdir(pet_dir) if f == "pack.json" or f.endswith((".png", ".webp")))
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for name in files:
            info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            with open(os.path.join(pet_dir, name), "rb") as f:
                zf.writestr(info, f.read())


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--commit", default="", help="40-char git commit SHA holding dist/ and previews/")
    args = ap.parse_args()

    os.makedirs(DIST_DIR, exist_ok=True)
    entries = []
    for pid in sorted(os.listdir(PETS_DIR)):
        pdir = os.path.join(PETS_DIR, pid)
        manifest_path = os.path.join(pdir, "pack.json")
        if not os.path.isfile(manifest_path):
            continue
        with open(manifest_path, encoding="utf-8") as f:
            pack = json.load(f)
        out_zip = os.path.join(DIST_DIR, f"{pid}.zip")
        build_zip(pdir, out_zip)
        anims = pack.get("animations", {})
        frames = sum(len(a.get("frames", [])) for a in anims.values())
        ext = pack.get("intelli", {})
        store_meta = pack.get("store", {})
        entry = {
            "id": pack["id"],
            "name": pack["name"],
            "version": pack.get("version", "1.0.0"),
            "description": store_meta.get("description") or ext.get("about", ""),
            "authors": store_meta.get("authors") or [{"name": pack.get("author", "Intelli AI")}],
            "license": pack.get("license", "MIT"),
            "tags": store_meta.get("tags", []),
            "emoji": ext.get("emoji", ""),
            "pixel_art": bool(pack.get("pixelArt", False)),
            "animations": len(anims),
            "frames": frames,
            "states": sorted(pack.get("states", {}).keys()),
            "preview": f"previews/{pid}.png" if os.path.isfile(os.path.join(PREVIEWS_DIR, f"{pid}.png")) else "",
            "zip": f"dist/{pid}.zip",
            "size": os.path.getsize(out_zip),
            "sha256": sha256_file(out_zip),
            "source": pack.get("source", "https://github.com/spidertox/Intelli-pets"),
        }
        if len(args.commit) == 40:
            entry["commit"] = args.commit
            if entry["preview"]:
                entry["preview_commit"] = args.commit
        entries.append(entry)

    index = {
        "format": "intelli-pet-index",
        "format_version": 1,
        "pets": entries,
    }
    out_index = os.path.join(ROOT, "index.json")
    with open(out_index, "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"Built {len(entries)} pet packs -> {out_index}")


if __name__ == "__main__":
    main()

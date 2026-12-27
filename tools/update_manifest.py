#!/usr/bin/env python3
"""Rewrites PACKAGE_MANIFEST.json after the template changes. Usage: update_manifest.py <version>"""
import hashlib, json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[1]
files = {}
for f in sorted(root.rglob("*")):
    name = f.relative_to(root).as_posix()
    if not f.is_file() or name == "PACKAGE_MANIFEST.json" or any(p.startswith(".") or p == "__pycache__" for p in f.relative_to(root).parts): continue
    data = f.read_bytes()
    files[name] = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
(root / "PACKAGE_MANIFEST.json").write_text(json.dumps({"version": sys.argv[1], "files": files}, indent=2) + "\n")
print(len(files), "files")

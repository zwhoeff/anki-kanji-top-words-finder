"""Build an Anki-installable .ankiaddon from a repository, without user data.

Usage: python scripts/build_ankiaddon.py
"""
from __future__ import annotations
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parent.parent
meta = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
pkg = meta["package"]
ver = meta.get("human_version", "local")
out = ROOT / "dist" / f"{pkg}-{ver}.ankiaddon"
out.parent.mkdir(exist_ok=True)
exclude_dirs = {".git", ".github", "scripts", "tests", "dist", "docs", "screenshots", "__pycache__", "user_files"}
exclude_names = {"meta.json", ".gitignore", "CONTRIBUTING.md", "SECURITY.md", "NOTICE_RELEASE.md"}
with ZipFile(out, "w", compression=ZIP_DEFLATED) as z:
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(ROOT)
        if any(part in exclude_dirs for part in rel.parts):
            continue
        if p.name in exclude_names or p.name.startswith(".") or p.suffix in {".pyc", ".pyo", ".log"}:
            continue
        z.write(p, rel.as_posix())
with ZipFile(out) as z:
    if z.testzip() is not None:
        raise RuntimeError("Archive failed integrity check")
    if "manifest.json" not in z.namelist() or "__init__.py" not in z.namelist():
        raise RuntimeError("Missing required add-on entry point or manifest")
print(f"Built {out}")

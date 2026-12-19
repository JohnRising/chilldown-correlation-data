"""Assemble the replication archive of the chilldown-lowg paper (published through GitHub -> Zenodo).

    cd chilldown-lowg && python3 analysis/build_zenodo_package.py

Writes ``zenodo-package/`` (deleted and rebuilt on each run) with the same directory layout as this repository
(``ofchill/``, ``analysis/``, ``data/``, ``notes/``, ``results_v052/``, ``paper/figures/``, ``paper/tables/``), so the
scripts run unchanged from inside the package. Code, notes and data are the git-tracked files only (no untracked
scratch work). From ``results_v052/`` every result set is copied, and of ``_cache/`` only the runs that an
``index.json`` references. Third-party rules (paper/SUBMISSION.md, "Third-party data"): ``lit/`` (source PDFs) is
never included; of ``data/`` only the folders the paper uses, without image files (QC overlays draw the digitized
values over the source figures) and without the database-only Ramé et al. (2014) files.
"""
import hashlib
import json
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "zenodo-package"
RES = "results_v052"
DATA_SETS = ["uf2016", "hartwig2022_F2", "darr2016ijhmt_1g_vertical", "kaist_7m", "grc_lh2_upflow",
             "grc_ch4o2_horizontal", "nbs9264", "nbs9264_fig09", "nbs_cr91256_length", "uf2017_npj"]
DATA_SKIP_SUFFIX = {".png", ".jpg", ".jpeg", ".pdf"}
DATA_SKIP_NAME = ("rame2014",)
TOP_FILES = ["requirements-v052.txt", "requirements-v050.txt"]
UNTRACKED = ["analysis/redesign/out/db.pkl", "analysis/redesign/out/dba.pkl", "analysis/redesign/out/dba_c15.pkl"]
IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store")
WARN_MB, MAX_MB = 50, 100


def tracked(*paths):
    out = subprocess.run(["git", "ls-files", "-z", "--", *paths], cwd=ROOT, capture_output=True, check=True).stdout
    return [p for p in out.decode().split("\0") if p and (ROOT / p).is_file()]


def put(rel):
    dst = PKG / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / rel, dst)


def keep_data(rel):
    p = Path(rel)
    return (p.parts[1] in DATA_SETS and p.suffix.lower() not in DATA_SKIP_SUFFIX
            and not any(s in p.name for s in DATA_SKIP_NAME))


def referenced_hashes(res):
    cache = res / "_cache"
    hashes = set()

    def walk(x):
        if isinstance(x, dict):
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
        elif isinstance(x, str) and len(x) >= 12 and (cache / f"{x}.json").exists():
            hashes.add(x)  # keys are a hex hash, sometimes with a suffix such as _seg15

    for idx in res.rglob("index.json"):
        if "_cache" not in idx.parts:
            walk(json.load(open(idx)))
    return hashes


def main():
    if PKG.exists():
        shutil.rmtree(PKG)
    PKG.mkdir()
    for rel in tracked("ofchill", "analysis", "notes", "paper/figures", "paper/tables"):
        put(rel)
    for rel in tracked("data"):
        if keep_data(rel):
            put(rel)
    for rel in TOP_FILES + UNTRACKED:
        put(rel)

    # results: every set of results_v052/ without the cache; of the cache only the referenced runs
    res = ROOT / RES
    shutil.copytree(res, PKG / RES, ignore=shutil.ignore_patterns("_cache", "__pycache__", "*.pyc", ".DS_Store"))
    cache_dst = PKG / RES / "_cache"
    cache_dst.mkdir()
    hashes = referenced_hashes(res)
    missing = []
    for h in sorted(hashes):
        for ext in ("npz", "json"):
            s = res / "_cache" / f"{h}.{ext}"
            if s.exists():
                shutil.copy2(s, cache_dst / s.name)
            elif ext == "npz":
                missing.append(h)
    print(f"{RES}: {len(hashes)} referenced runs, {len(missing)} without a history file")

    # top-level documents are authored in zenodo-meta/ and copied verbatim
    for f in (ROOT / "zenodo-meta").iterdir():
        shutil.copy2(f, PKG / f.name)

    files = sorted(f for f in PKG.rglob("*") if f.is_file())
    left = [f for f in files if f.suffix in {".md", ".tex", ".json", ".cff", ".txt", ".py", ".sh"}
            and "X" * 7 in f.read_text(errors="ignore")]
    if left:
        print("WARNING: DOI placeholder in", [str(f.relative_to(PKG)) for f in left])
    big = [(f.stat().st_size / 1e6, f) for f in files if f.stat().st_size > WARN_MB * 1e6]
    for mb, f in big:
        print(f"{'ERROR' if mb > MAX_MB else 'WARNING'}: {f.relative_to(PKG)} is {mb:.0f} MB")

    # checksum manifest (excluding itself)
    lines = [f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(PKG).as_posix()}"
             for f in files if f.name != "MANIFEST.sha256"]
    (PKG / "MANIFEST.sha256").write_text("\n".join(lines) + "\n")
    size = sum(f.stat().st_size for f in PKG.rglob("*") if f.is_file())
    print(f"{len(lines)} files, {size / 1e6:.1f} MB -> {PKG}")


if __name__ == "__main__":
    main()

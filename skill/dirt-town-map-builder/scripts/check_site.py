"""Validate a Dirt Town site folder before writing it to the game.
usage: python check_site.py <site_folder>   (the folder holding <name>.toml and its images)
Exit code 1 if anything would crash the game or is very likely wrong."""
import sys, re, pathlib, tomllib
from PIL import Image

folder = pathlib.Path(sys.argv[1]); tomls = list(folder.glob("*.toml"))
if len(tomls) != 1: sys.exit(f"expected one .toml in {folder}, found {len(tomls)}")
p = tomls[0]; text = p.read_text(); errs, warns = [], []
try:
    d = tomllib.loads(text)
except Exception as e:
    sys.exit(f"FATAL: TOML does not parse: {e}")
rows = d.get("recipe", []); site = d.get("site", {}); mats = site.get("materials", [])
if d.get("name") != p.stem: warns.append(f'name = "{d.get("name")}" differs from the file name "{p.stem}" (keep the name the game gave the site)')
if len(mats) > 16: errs.append(f"[site] materials has {len(mats)} entries: the game holds 16 at most (fatal)")
used = set()
for r in rows:
    if "material" in r: used.add(r["material"])
    if r.get("tool") in ("cover",) or (r.get("tool") == "site_set" and r.get("kind") == "layers"): used |= set(r.get("materials", []))
missing = sorted(used - set(mats))
if missing: errs.append(f"materials used but not in [site] materials (fatal): {missing}")
for r in rows:
    if r.get("tool") == "site_set" and r.get("kind") == "layers":
        m = r["materials"]
        if m and m[0] in ("topsoil", "duff", "sand") and len(m) > 1:
            errs.append(f"soil layers {m} look upside down: the list is bottom to top (put topsoil last)")
rect = next((r["rect"] for r in rows if r.get("tool") == "site_rect"), None)
if not rect: warns.append("no site_rect row: the site keeps the size it was created with")
else:
    w, dpt = rect[2] - rect[0], rect[3] - rect[1]
    if w > 1024 or dpt > 1024: errs.append(f"site_rect {w} x {dpt} m is larger than the 1024 m maximum")
for r in rows:
    f = r.get("file")
    if f:
        fp = folder / f
        if not fp.exists(): warns.append(f'{r["tool"]} row uses "{f}", which is not in this folder: fine only if it is already in the game\'s site folder')
        else:
            im = Image.open(fp)
            if r["tool"] == "heightmap" and im.mode not in ("I;16", "I;16B", "I", "I;16L"): warns.append(f"heightmap {f} is mode {im.mode}, expected 16-bit greyscale")
            if r["tool"] in ("heightmap", "cover") and rect and im.size != (r.get("size_x", im.size[0]), r.get("size_z", im.size[1])):
                warns.append(f"{f} is {im.size}, row says size {r.get('size_x')} x {r.get('size_z')} (1 px should be 1 m)")
feeders = [r for r in rows if r.get("tool") == "machine" and r.get("name") == "feeder"]
if len(feeders) > 1: warns.append(f"{len(feeders)} feeders: only one load-out per site is known to work")
if feeders and "loadout" not in d: errs.append("a feeder row exists but there is no [loadout] table")
hm = [r for r in rows if r.get("tool") == "heightmap"]
wl = [r for r in rows if r.get("tool") == "water_level"]
if hm and wl:
    low = hm[0].get("low", 0); fld = d.get("field", {}).get("height", 30)
    lowest = min(r["height"] for r in wl)
    if lowest < low + fld - 1: warns.append(f"lowest water_level height {lowest} is below heightmap low + field ({low} + {fld}): water heights are absolute, add the field height")
if "[avatar]" not in text: warns.append("no [avatar] table: the player start is not set")
from collections import Counter
# Missions: the game skips a task whose id is not the next one (site-wide, in row order), and everything that hangs on it.
nt, seen = 0, set()
for r in rows:
    if r.get("tool") == "task_add":
        if r.get("id") != f"task:{nt}": errs.append(f"task_add {r.get('id')}: the next id must be task:{nt}; the game skips this job and all after it")
        nt += 1; seen.add(r.get("mission", 0))
    elif r.get("tool") == "mission_set" and r.get("mission", 0) not in seen:
        errs.append(f"mission_set \"{r.get('title')}\" stands before the first job of mission {r.get('mission', 0)}; the game skips it")
print(f"{p.name}: {len(rows)} rows; tools {dict(Counter(r.get('tool') for r in rows).most_common(12))}")
print(f"materials ({len(mats)}): {mats}")
for w in warns: print("WARN ", w)
for e in errs: print("ERROR", e)
print("OK" if not errs else "FIX THE ERRORS BEFORE WRITING TO THE GAME")
sys.exit(1 if errs else 0)

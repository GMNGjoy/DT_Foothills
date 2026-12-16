"""dtmap: build Dirt Town sites (recipe TOML + heightmap) from numpy terrain.

Conventions (verified on a 1024 m site, Dec 2026):
  * Work on a north-up image grid H[row, col] in metres, 1 px = 1 m.
  * Game x = col, game z = row + Z0 (the site_rect starts at z = Z0).
  * In-game height = heightmap height + FIELD (30 m). Absolute-height rows (water_level) add FIELD.
  * Soil layers are listed bottom to top. [site] materials: 16 at most, and every used material listed.
Requires numpy, scipy, pillow, matplotlib.
"""
from __future__ import annotations
import json, math, re
from dataclasses import dataclass, field as dc_field
import numpy as np
from scipy import ndimage
from PIL import Image

FIELD = 30.0
ALL_MATERIALS = ["sand", "gravel", "asphalt", "ice", "snow", "rock", "roadmix", "concrete", "duff", "topsoil",
                 "dirt", "quartz", "quartz_gravel", "rusty_ore", "blue_ore_2", "rusty_ore_2", "clay"]


# --------------------------------------------------------------------------- site and coordinates
@dataclass
class Site:
    name: str
    width: int = 1024          # metres east-west (<= 1024)
    depth: int = 1024          # metres north-south (<= 1024)
    z0: float = 0.0            # z of the north edge (site_rect = [0, z0, width, z0 + depth])
    field: float = FIELD
    low: float = 1.0           # heightmap black, metres
    high: float = 120.0        # heightmap white, metres

    def x(self, col): return round(float(col), 2)
    def z(self, row): return round(float(row) + self.z0, 2)
    def pt(self, col, row, v=0): return [self.x(col), self.z(row), v]
    @property
    def centre(self): return self.width / 2, self.z0 + self.depth / 2


# --------------------------------------------------------------------------- TOML inline rows
def _val(v):
    if isinstance(v, bool): return "true" if v else "false"
    if isinstance(v, str): return json.dumps(v)
    if isinstance(v, (int, np.integer)): return str(int(v))
    if isinstance(v, (float, np.floating)):
        f = round(float(v), 4)
        return str(int(f)) if f == int(f) and abs(f) < 1e9 else repr(f)
    if isinstance(v, (list, tuple, np.ndarray)): return "[" + ", ".join(_val(a) for a in v) + "]"
    raise TypeError(type(v))

def row(tool, **kw):
    """One recipe row as an inline TOML table. Keyword order is kept."""
    parts = [f'tool = "{tool}"'] + [f"{k} = {_val(v)}" for k, v in kw.items() if v is not None]
    return "  { " + ", ".join(parts) + " },"


# --------------------------------------------------------------------------- terrain helpers
def fbm(shape, seed, octaves=6, base=4, persistence=0.5):
    """Fractal noise in [-1, 1] for an (rows, cols) grid."""
    n = max(shape); rng = np.random.default_rng(seed)
    out = np.zeros((n, n)); amp = tot = 0.0; amp = 1.0
    for o in range(octaves):
        cells = base * 2 ** o
        g = rng.standard_normal((cells + 3, cells + 3))
        z = ndimage.zoom(g, (n + 2 * n / cells) / (cells + 3), order=3)
        off = int(n / cells); z = z[off:off + n, off:off + n]
        if z.shape != (n, n): z = np.resize(z, (n, n))
        out += amp * z; tot += amp; amp *= persistence
    out /= tot; out /= (np.abs(out).max() + 1e-9)
    return out[:shape[0], :shape[1]]

def ridged(shape, seed, octaves=6, base=4):
    return (1 - np.abs(fbm(shape, seed, octaves, base, 0.55))) ** 2

def smoothstep(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1); return t * t * (3 - 2 * t)

def grid(H):
    return np.mgrid[0:H.shape[0], 0:H.shape[1]]          # R, C

def gauss(R, C, row, col, r_rows, r_cols=None, ang=0.0):
    r_cols = r_rows if r_cols is None else r_cols
    c, s = math.cos(ang), math.sin(ang)
    u = (c * (C - col) + s * (R - row)) / r_cols; v = (-s * (C - col) + c * (R - row)) / r_rows
    return np.exp(-(u * u + v * v))

def terrace(h, step, riser=0.3, offset=0.0):
    """Quantise heights into flat treads with steep risers (riser = fraction of a step that is cliff)."""
    t = (h - offset) / step; f = t - np.floor(t)
    return offset + step * (np.floor(t) + smoothstep(1 - riser, 1, f))

def slope_deg(H):
    gy, gx = np.gradient(H); return np.degrees(np.arctan(np.hypot(gx, gy)))

def polyline_dist(R, C, pts):
    """Distance to a polyline of (col, row) points, and 0..1 position along it."""
    pts = np.asarray(pts, float); seg = np.hypot(*(pts[1:] - pts[:-1]).T); cum = np.r_[0, np.cumsum(seg)]
    best = np.full(R.shape, np.inf); pos = np.zeros(R.shape)
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]; ab = b - a; L2 = (ab ** 2).sum()
        t = np.clip(((C - a[0]) * ab[0] + (R - a[1]) * ab[1]) / L2, 0, 1)
        d = np.hypot(C - (a[0] + t * ab[0]), R - (a[1] + t * ab[1])); m = d < best
        best[m] = d[m]; pos[m] = (cum[i] + t[m] * seg[i]) / cum[-1]
    return best, pos

def smooth_path(pts, k=8):
    pts = np.asarray(pts, float); P = np.vstack([pts[0], pts, pts[-1]]); out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for t in np.linspace(0, 1, k, endpoint=False):
            out.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(pts[-1]); return np.array(out)

def carve_river(H, pts, width=6.0, bank=10.0, depth=2.0):
    """Carve a channel along (col,row) points whose bed only ever falls. Returns (H, channel_mask, bed)."""
    R, C = grid(H); path = smooth_path(pts)
    d, pos = polyline_dist(R, C, path)
    # bed along the path: running minimum of ground height minus depth
    samples = np.array([H[int(np.clip(r, 0, H.shape[0] - 1)), int(np.clip(c, 0, H.shape[1] - 1))] for c, r in path])
    bed_line = np.minimum.accumulate(samples - depth)
    bed = np.interp(pos, np.linspace(0, 1, len(bed_line)), bed_line)
    w = 1 - smoothstep(width * 0.5, width * 0.5 + bank, d)
    H2 = np.minimum(H, H * (1 - w) + bed * w)
    return H2, d < width * 0.5 + 1, bed

def carve_basin(H, mask, depth=2.5, ramp=6.0):
    """Dig a pond or bog bed: keep the rim level and ramp the bed down to `depth` below it.
    Returns (H, rim_level)."""
    lvl = float(np.percentile(H[mask], 97)) + 0.15
    inside = ndimage.distance_transform_edt(mask)
    bed = lvl - 0.6 - (depth - 0.6) * np.clip(inside / ramp, 0, 1)
    H2 = H.copy(); H2[mask] = np.minimum(H2[mask], bed[mask]); return H2, lvl

def level_pad(H, col, row, size, level=None, feather=14):
    """Flatten a square pad in the heightmap (no absolute-height rows needed). Returns (H, level)."""
    R, C = grid(H); half = size / 2
    if level is None: level = float(np.median(H[int(row - half):int(row + half), int(col - half):int(col + half)]))
    d = np.maximum(np.abs(C - col) - half, np.abs(R - row) - half)
    w = smoothstep(0, 1, 1 - d / feather)
    return H * (1 - w) + level * w, level


# --------------------------------------------------------------------------- masks to brush strokes
def run_strokes(mask, row_step=28, col_step=8, band=6, min_len=2):
    """Horizontal strokes covering a mask: lists of (col, row) points. For grass and broad paint."""
    out = []
    for r in range(row_step // 2, mask.shape[0], row_step):
        on = mask[max(r - band, 0):r + band].any(0); run = []
        for c in list(range(0, mask.shape[1], col_step)) + [None]:
            if c is not None and on[c]: run.append((c, r)); continue
            if len(run) >= min_len: out.append(run)
            run = []
    return out

def sweep_strokes(mask, spacing=16):
    """Serpentine strokes for trees (splits when the next point is far away)."""
    pts = []
    for i, r in enumerate(range(spacing // 2, mask.shape[0], spacing)):
        cs = [c for c in range(spacing // 2, mask.shape[1], spacing) if mask[r, c]]
        pts += [(c, r) for c in (cs if i % 2 == 0 else cs[::-1])]
    strokes, cur = [], []
    for p in pts:
        if cur and math.hypot(p[0] - cur[-1][0], p[1] - cur[-1][1]) > spacing * 1.6: strokes.append(cur); cur = []
        cur.append(p)
    if cur: strokes.append(cur)
    return strokes

def chain_strokes(mask, step=2, gap=4.5, max_pts=40):
    """Follow thin line features (cliff faces) point to point. Breaks at gaps so strokes never jump across ledges."""
    lab, n = ndimage.label(mask, structure=np.ones((3, 3))); out = []
    for i in range(1, n + 1):
        yy, xx = np.nonzero(lab == i)
        if len(xx) < 6: continue
        P = np.c_[xx, yy].astype(float); used = np.zeros(len(P), bool)
        cur = int(np.argmin(P[:, 0] + P[:, 1])); used[cur] = True; seq = [[cur]]
        for _ in range(len(P) - 1):
            d = np.hypot(*(P - P[cur]).T); d[used] = 1e9; j = int(np.argmin(d)); used[j] = True
            if d[j] > gap: seq.append([])
            seq[-1].append(j); cur = j
        for s in seq:
            Q = P[s][::step]
            for k in range(0, len(Q), max_pts):
                seg = Q[k:k + max_pts + 1]
                if len(seg) >= 2: out.append([(int(a), int(b)) for a, b in seg])
    return out

def face_mask(H, min_slope=35, zone=None):
    """Steep cells (cliffs and terrace risers), optionally limited to a zone mask."""
    m = slope_deg(H) > min_slope
    return m & zone if zone is not None else m


# --------------------------------------------------------------------------- row builders
def base_rows(site, layers_bottom_to_top, season="summer", wetness=0.0, heightmap_file="heightmap.png"):
    """Weather, rect, soil layers (bottom -> top) and the heightmap row."""
    cx, cz = site.centre
    mats = [m for m, _ in layers_bottom_to_top]; th = [t for _, t in layers_bottom_to_top]
    return [row("site_set", kind="weather", season=season, wetness=wetness),
            row("site_rect", rect=[0, site.z0, site.width, site.z0 + site.depth]),
            row("site_set", kind="layers", materials=mats, thicknesses=th, densities=[1] * len(mats), moistures=[0] * len(mats)),
            row("heightmap", x=cx, z=cz, size_x=site.width, size_z=site.depth, file=heightmap_file, low=site.low, high=site.high)]

def cover_row(site, file, materials, thicknesses):
    cx, cz = site.centre
    return row("cover", x=cx, z=cz, size_x=site.width, size_z=site.depth, file=file, materials=materials, thicknesses=thicknesses)

def paint_rows(site, strokes, material, depth, radius, group):
    return [row("paint", material=material, x=site.x(s[0][0]), z=site.z(s[0][1]), radius=radius, thickness=depth,
                points=[site.pt(c, r) for c, r in s], group=group) for s in strokes]

def grass_rows(site, meadow_mask, group="map/ground/grass", radius=22):
    return [row("vegetation", kinds=["grass"], x=site.x(s[0][0]), z=site.z(s[0][1]), radius=radius, hardness=0.5,
                points=[site.pt(c, r) for c, r in s], group=group) for s in run_strokes(meadow_mask)]

def patch_rows(site, mask, kinds, spacing=22, radius=16, group="map/ground/patches"):
    return [row("vegetation", kinds=kinds, x=site.x(s[0][0]), z=site.z(s[0][1]), radius=radius, hardness=0.5,
                brush="splatter_blobs", yaw_deg=0, points=[site.pt(c, r) for c, r in s], group=group)
            for s in sweep_strokes(mask, spacing)]

def tree_rows(site, H, no_tree, coverage=0.33, seed=1, group="map/trees"):
    """Oak and birch in the lowlands, pine only on steep or high ground, mixed between, in noise clumps."""
    rng = np.random.default_rng(seed); hn = (H - H.min()) / (np.ptp(H) + 1e-9)
    sl = ndimage.gaussian_filter(slope_deg(H), 6)
    steep = (sl > 21) | (hn > 0.68); low = (hn < 0.42) & (sl < 13) & ~steep; mid = ~steep & ~low
    clump = ndimage.gaussian_filter(rng.standard_normal(H.shape), 22)
    def take(z, f):
        z = z & ~no_tree
        return z & (clump >= np.quantile(clump[z], 1 - f)) if z.any() else z
    zones = {("pine",): take(steep, min(1, coverage * 1.6)), ("oak", "birch"): take(low, coverage * 0.85),
             ("pine", "birch", "oak"): take(mid, coverage)}
    out = []
    for kinds, m in zones.items():
        for s in sweep_strokes(m, 16):
            out.append(row("tree_brush", kinds=list(kinds), x=site.x(s[0][0]), z=site.z(s[0][1]), radius=12, hardness=0.5,
                           strength=0.5, seed=int(rng.integers(1, 2 ** 31)), points=[site.pt(c, r) for c, r in s], group=group))
    return out

def thin_rows(site, col, row_, radius, group, trees=True, plants=True):
    out = []
    if trees: out.append(row("tree_thin", kinds=["pine", "birch", "oak"], x=site.x(col), z=site.z(row_), radius=radius,
                             hardness=1, seed=int(col * 31 + row_), points=[site.pt(col, row_)], group=group))
    if plants: out.append(row("vegetation_thin", kinds=["grass", "hay", "heath", "ditch", "scrub", "lawn", "flowers"],
                              x=site.x(col), z=site.z(row_), radius=radius * 0.8, hardness=1, points=[site.pt(col, row_)], group=group))
    return out

def forest_floor_row(site, rocks=20, seed=1):
    cx, cz = site.centre
    return row("forest_floor", x=cx, z=cz, radius=0, hardness=0.5, material="duff", spacing=7.3, vary=0.35, scale=10,
               octaves=2, density=0.6, hummock_radius=0.6, hummock_height=0.4, hummock_fraction=0.03, rise_height=1.7,
               rise_edge=0.2, rise_shore=4, rise_vary=0.7, rise_scale=2, road_fade=6, topsoil=0.6, scrub="scrub",
               scrub_on=0.3, scrub_band=0.5, heath="heath", floor_on=0.7, floor_band=0.3, rocks=rocks,
               rock_half_min=0.3, rock_half_max=1.2, rock_sink=[0.3, 0.9], rock_moss=[0.2, 0.6], seed=seed)

def boulder_rows(site, centres, group="map/boulders", radius=14, strength=0.04):
    return [row("rock_brush", x=site.x(c), z=site.z(r), half=[0.8, 0.8, 0.8], seed=5000 + i, radius=radius, hardness=0.5,
                strength=strength, size_on=True, half_min=0.5, half_max=2.0, sink=[0.15, 0.5], moss=0.3, group=group)
            for i, (c, r) in enumerate(centres)]

def pond_rows(site, H, mask, level, group, rim="heath", swamp=True, step=14, stamp_r=12):
    """A swamp basin (relative) plus water_level stamps at the absolute surface (rim level + FIELD)."""
    ys, xs = np.nonzero(mask); out = []
    if swamp:
        rad = max(8.0, round(math.sqrt(mask.sum() / math.pi) * 1.05, 1))
        cc, rr = int(xs.mean()), int(ys.mean())
        out += thin_rows(site, cc, rr, rad, group, plants=False)
        out.append(row("swamp", x=site.x(cc), z=site.z(rr), radius=rad, hardness=0.5, height=1.4, material="topsoil", basin=1.8,
                       shore=1, bed=0.5, density=0.4, tussock_radius=0.5, tussock_height=0.45, tussock_fraction=0.06,
                       sedge="ditch", sedge_depth=0.15, rim=rim, seed=int(cc + rr), group=group))
    for r in range(ys.min(), ys.max() + 1, step):
        for c in range(xs.min(), xs.max() + 1, step):
            if mask[r, c]:
                out.append(row("water_level", x=site.x(c), z=site.z(r), radius=stamp_r, height=round(level + site.field, 2), group=group))
    return out

def river_rows(site, path_pts, bed, H, depth_water=1.4, spacing=8, group="map/water/river"):
    """water_level stamps every `spacing` m along a carved channel, `depth_water` above its bed (absolute)."""
    out = []; P = smooth_path(path_pts, 12); last = None
    for c, r in P:
        if last is not None and math.hypot(c - last[0], r - last[1]) < spacing: continue
        ci, ri = int(np.clip(c, 0, H.shape[1] - 1)), int(np.clip(r, 0, H.shape[0] - 1))
        out.append(row("water_level", x=site.x(ci), z=site.z(ri), radius=5, height=round(float(bed[ri, ci]) + depth_water + site.field, 2), group=group))
        last = (c, r)
    return out

def spring_row(site, col, row_, rate=0.05, radius=6, group="map/water/springs"):
    return row("spring", x=site.x(col), z=site.z(row_), radius=radius, rate=rate, group=group)

def block_row(site, col, row_, size, material="gravel", group="map/pads"):
    sx, sz = (size, size) if np.isscalar(size) else size
    return row("block", material=material, at=[site.x(col), site.z(row_)], sx=sx, sz=sz, height=0.3, firm=True, layer="top", group=group)

def road_rows(site, rid, pts, name, layers="dirt", width=6, wear=None, grade=True, thin=True):
    """A road through (col, row) points. layers 'paved' or 'dirt'. The game adds power poles along it."""
    g = f"map/roads/{name}"; P = [[site.x(c), site.z(r)] for c, r in pts]
    out = [f"  # {name}"]
    if thin: out += [row("tree_thin", kinds=["pine", "birch", "oak"], x=x, z=z, radius=width + 3, hardness=1, seed=rid * 100 + i,
                         points=[[x, z, 0]], group=g) for i, (x, z) in enumerate(P[::2])]
    out.append(row("road", id=f"edit:{rid}", layers=layers, grade=grade, width=width, margin=5, smooth=20, firm=False, points=P[:2], group=g))
    out += [row("node_extend", id=f"edit:{rid}", at=a, to=b, group=g) for a, b in zip(P[1:], P[2:])]
    if wear: out.append(row("road_wear_set", id=f"edit:{rid}", wear=wear, group=g))
    return out

def teardrop(edge, neck, centre, radius=13.0, lane=3.0, n=28):
    """Truck road points: in-lane from off the map edge to the neck, a loop, and back out. All (col, row)."""
    e, k, c = map(lambda p: np.array(p, float), (edge, neck, centre))
    d = (k - e) / np.linalg.norm(k - e); perp = np.array([-d[1], d[0]])
    a0 = math.atan2(k[1] - c[1], k[0] - c[0])
    loop = [tuple(c + radius * np.array([math.cos(a0 - 0.35 - t), math.sin(a0 - 0.35 - t)])) for t in np.linspace(0, 2 * math.pi - 0.7, n)]
    return [tuple(e - perp * lane / 2), tuple(k - perp * lane / 2)] + loop + [tuple(k + perp * lane / 2), tuple(e + perp * lane / 2)]

def loadout_rows(site, feeder, trucks, group="map/load-out"):
    """feeder = (col, row, yaw); trucks = [(col, row, yaw), (col, row, yaw)]. Also needs the [loadout] table."""
    fc, fr, fy = feeder
    out = [row("machine", name="feeder", x=site.x(fc), z=site.z(fr), yaw_deg=fy, locked="The load-out runs itself", group=group)]
    for i, (c, r, y) in enumerate(trucks):
        out.append(row("machine", name="hooklift", x=site.x(c), z=site.z(r), yaw_deg=y, locked="The load-out's truck", group=group))
    for i, (c, r, y) in enumerate(trucks):
        out.append(row("spawn", machine="hooklift" if i == 0 else f"hooklift_{i + 1}", x=site.x(c), z=site.z(r), yaw_deg=y, carried="tipper", group=group))
    return out

def task_rows_example(site):
    """Mission rows in the format seen in working sites (not yet tested by us)."""
    return [row("task_add", id="task:0", kind="sold", name="ironstone", sheet="Sell ironstone, {}", bill="Ironstone sold", material="rusty_ore", tonnes=150),
            row("task_add", id="task:1", kind="sold", name="azurite", sheet="Sell azurite, {}", bill="Azurite sold", material="blue_ore_2", tonnes=60)]


# --------------------------------------------------------------------------- writing
def write_heightmap(H, path, site):
    """16-bit PNG, black = site.low, white = site.high. Clips to that range."""
    Hc = np.clip(H, site.low, site.high)
    Image.fromarray(np.round((Hc - site.low) / (site.high - site.low) * 65535).astype(np.uint16)).save(path)
    return Hc

def write_site(path, site, rows, materials, start, loadout=True, extra_tables=""):
    """Write <name>.toml. start = (col, row) of the spawn: avatar, loader and dozer go there.
    materials: the [site] table (<= 16, must include every material used)."""
    if len(materials) > 16: raise ValueError(f"{len(materials)} materials: the game holds 16 at most")
    c, r = start; x, z = site.x(c), site.z(r)
    txt = [f'name = "{site.name}"', "recipe = ["] + rows + ["]", "", "[site]",
           "materials = " + _val(materials), "cells = 512", "cell_size = 0.25", "base = 0.0",
           "layers = [", '  { material = "dirt", thickness = 30, density = 1 },', "]", ""]
    if loadout: txt += ["[loadout]", 'feeder = "feeder"', 'trucks = ["hooklift", "hooklift_2"]', ""]
    txt += ["[field]", "spacing = 10", f"height = {int(site.field)}", "", "[avatar]", f"position = [{x}, {z}]", "yaw = 0", "",
            "[[large_loader]]", f"x = {x - 8}", f"z = {z}", "yaw_deg = 90", "", "[dozer]", f"x = {x + 8}", f"z = {z}", "yaw_deg = 270", ""]
    if extra_tables: txt.append(extra_tables)
    open(path, "w").write("\n".join(txt) + "\n")

def carry_editor_rows(old_toml_text, new_rows):
    """Keep rows the editor added (camera view, open edge) when replacing a file the editor has saved."""
    keep = [l for l in old_toml_text.splitlines() if 'tool = "view_set"' in l or 'kind = "open_edge"' in l]
    return keep + [r for r in new_rows if r not in keep]


# --------------------------------------------------------------------------- preview from the file's own rows
def render_preview(H, toml_text, out_png, site, title=""):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.colors import LightSource
    fig, ax = plt.subplots(figsize=(11, 11 * site.depth / site.width), dpi=100)
    ext = (0, site.width, site.depth, 0)
    ax.imshow(LightSource(315, 40).shade(H, plt.cm.gist_earth, vert_exag=2, blend_mode="soft"), extent=ext, alpha=.65)
    ax.contour(np.arange(H.shape[1]), np.arange(H.shape[0]), H, levels=np.arange(0, H.max() + 10, 10), colors="k", linewidths=.3, alpha=.45)
    rz = lambda z: float(z) - site.z0
    col = {"rock": "#333", "blue_ore_2": "#1530ff", "rusty_ore": "#d2261a", "quartz": "white"}
    wl = [];
    for l in toml_text.splitlines():
        m = re.search(r'tool = "paint", material = "([a-z_0-9]+)".*?points = \[(.*)\]', l)
        if m and m.group(1) in col:
            P = np.array(re.findall(r"\[([-0-9.]+), ([-0-9.]+), [-0-9.]+\]", m.group(2)), float)
            if len(P): ax.plot(P[:, 0], [rz(z) for z in P[:, 1]], color=col[m.group(1)], lw=2)
        m = re.search(r'tool = "water_level", x = ([-0-9.]+), z = ([-0-9.]+)', l)
        if m: wl.append((float(m.group(1)), rz(m.group(2))))
        m = re.search(r'tool = "(machine|attachment)", name = "([a-z_]+)", x = ([-0-9.]+), z = ([-0-9.]+)', l)
        if m: ax.plot(float(m.group(3)), rz(m.group(4)), "P", ms=10, mfc="orange", mec="k"); ax.text(float(m.group(3)) + 6, rz(m.group(4)), m.group(2), fontsize=7)
        m = re.search(r'tool = "block", material = "([a-z_]+)", at = \[([-0-9.]+), ([-0-9.]+)\], sx = ([0-9.]+), sz = ([0-9.]+)', l)
        if m:
            x, z, sx, sz = float(m.group(2)), rz(m.group(3)), float(m.group(4)), float(m.group(5))
            ax.add_patch(plt.Rectangle((x - sx / 2, z - sz / 2), sx, sz, fc="silver", ec="k", alpha=.8))
    if wl: ax.scatter(*zip(*wl), s=6, c="#1e64d2", alpha=.6)
    roads = {}
    for l in toml_text.splitlines():
        m = re.search(r'tool = "road", id = "([^"]+)", layers = "([a-z]+)".*?points = \[\[([-0-9.]+), ([-0-9.]+)\], \[([-0-9.]+), ([-0-9.]+)\]\]', l)
        if m: roads[m.group(1)] = (m.group(2), [(float(m.group(3)), rz(m.group(4))), (float(m.group(5)), rz(m.group(6)))])
        m = re.search(r'node_extend", id = "([^"]+)", at = \[[^\]]+\], to = \[([-0-9.]+), ([-0-9.]+)\]', l)
        if m and m.group(1) in roads: roads[m.group(1)][1].append((float(m.group(2)), rz(m.group(3))))
    for lay, P in roads.values():
        P = np.array(P); ax.plot(P[:, 0], P[:, 1], color="#444" if lay == "paved" else "#8b5a2b", lw=2.5, ls="-" if lay == "paved" else "--")
    av = re.search(r"\[avatar\]\nposition = \[([-0-9.]+), ([-0-9.]+)\]", toml_text)
    if av: ax.plot(float(av.group(1)), rz(av.group(2)), "*", ms=18, mfc="lime", mec="k")
    ax.set_xlim(0, site.width); ax.set_ylim(site.depth, 0); ax.set_title(title or f"{site.name} (north up, 1 px = 1 m)")
    plt.tight_layout(); plt.savefig(out_png); plt.close(fig)

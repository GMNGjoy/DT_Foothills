"""Reusable builder for the game's own cliff row (the editor's SHAPES "profile" tool, kind "cliff").

See references/cliffs.md for the rules and the values that worked.

Rules of the row, as read from the game (dirttown.exe 0.1.0) and from an editor-made site (extreme_1):
- The path is drawn at FLOOR height (absolute game height: heightmap + 30 on this map). The wall has no height of
  its own: it rises from the path at face_deg until it meets the ground. So put the path under the place where
  the top of the wall should be, set back by wall_height / tan(face_deg).
- The floor lies on `side` of the direction of travel and is `width` metres wide (0 = only a wall).
  With x east and z south, "right" of travel is: heading west -> north, heading east -> south,
  heading south -> west, heading north -> east.
- face_deg 45 to 89.5; margin >= 0 (blend past both ends); relief >= 0 at relief_scale >= 0.5 (face detail);
  floor_relief >= 0 at floor_scale >= 0.5; offset within 20 m; round >= 0.
- Rock wall: rock_material (a material of the site) lays the wall as a body of that material, bare on the face
  and sinking under the soil behind the lip. rock_back_deg 0 (= no rock) or 30 to 85; rock_cover >= 0;
  rock_shelf 0 to 30 m (how far the rock runs on behind the lip before it sinks); rock_depth 0 to 30 m (how far
  it runs down under the floor).
"""
import math


def setback(wall_height, face_deg, extra=0.5):
    """Metres to move the path from the wanted top edge toward the floor side."""
    return wall_height / math.tan(math.radians(face_deg)) + extra


def right_of_travel(p0, p1):
    """Unit vector (x, z) pointing to the right of travel from p0 to p1 (x east, z south)."""
    dx, dz = p1[0] - p0[0], p1[1] - p0[1]
    n = math.hypot(dx, dz)
    return (-dz / n, dx / n)


def cliff_row(points_xz, floor_y, *, width, group, side="right", face_deg=76.0, margin=8.0, relief=1.5,
              relief_scale=8.0, floor_relief=0.3, floor_scale=18.0, round_m=0.0, seed=1, keep_vegetation=True,
              rock_material="rock", rock_back_deg=70.0, rock_cover=0.5, rock_shelf=8.0, rock_depth=2.0):
    """One recipe line. points_xz: [(x, z), ...] in travel order; floor_y: absolute floor height (one value or a list)."""
    assert len(points_xz) >= 2 and side in ("left", "right")
    assert 45 <= face_deg <= 89.5 and width >= 0 and margin >= 0 and relief_scale >= 0.5 and floor_scale >= 0.5
    assert rock_back_deg == 0 or 30 <= rock_back_deg <= 85
    assert 0 <= rock_shelf <= 30 and 0 <= rock_depth <= 30 and rock_cover >= 0
    ys = floor_y if isinstance(floor_y, (list, tuple)) else [floor_y] * len(points_xz)
    pts = ", ".join(f"[{x:g}, {z:g}, {y:g}]" for (x, z), y in zip(points_xz, ys))
    rock = ""
    if rock_material and rock_back_deg:
        rock = (f'rock_back_deg = {rock_back_deg:g}, rock_cover = {rock_cover:g}, rock_material = "{rock_material}", '
                f'rock_shelf = {rock_shelf:g}, rock_depth = {rock_depth:g}, ')
    keep = "keep_vegetation = true, " if keep_vegetation else ""
    return (f'  {{ tool = "profile", kind = "cliff", layer = "ground", width = {width:g}, height = 0, margin = {margin:g}, '
            f'side = "{side}", face_deg = {face_deg:g}, offset = 0, floor_relief = {floor_relief:g}, floor_scale = {floor_scale:g}, '
            f'round = {round_m:g}, {keep}{rock}relief = {relief:g}, relief_scale = {relief_scale:g}, seed = {seed}, '
            f'points = [{pts}], group = "{group}" }},')


# ---- tracing an existing steep band in the heightmap (added for issue #8) --------------------------------------------
def trace(Hs, guide, step=7.0, reach=11.0, edge_slope=0.6, z_row0=896.0):
    """Walk a guide line drawn roughly along the middle of a steep band, in travel order (the LOW side on the right).
    Hs is the heightmap in metres (lightly smoothed), indexed [z + z_row0, x]
    (z_row0 = -Z0 of the site_rect [0, Z0, W, Z0 + D]). At each station it finds the top edge and
    the foot across the band. Returns a list of dicts: p (station), r (unit vector to the right), t_top, t_foot
    (metres along r), h_top, h_foot (heightmap metres)."""
    import numpy as np
    from scipy import ndimage

    def hat(q):
        return float(ndimage.map_coordinates(Hs, [[q[1] + z_row0], [q[0]]], order=1)[0])

    g = np.array(guide, float)
    seg = np.hypot(*np.diff(g, axis=0).T); L = np.concatenate([[0], np.cumsum(seg)])
    out = []
    for d in np.arange(0, L[-1] + 0.01, step):
        i = min(int(np.searchsorted(L, d, side="right")) - 1, len(seg) - 1)
        p = g[i] + (g[i + 1] - g[i]) * (d - L[i]) / seg[i]
        r = np.array(right_of_travel(g[i], g[i + 1]))
        ts = np.arange(-reach, reach + 0.01, 0.5)
        hs = np.array([hat(p + t * r) for t in ts])
        dh = -np.gradient(hs, ts)                               # positive = falling toward the right
        k = int(np.argmax(ndimage.uniform_filter1d(dh, 5)))
        a = k
        while a > 0 and dh[a] > edge_slope: a -= 1
        b = k
        while b < len(ts) - 1 and dh[b] > edge_slope: b += 1
        out.append(dict(p=p, r=r, t_top=float(ts[a]), t_foot=float(ts[b]), h_top=float(hs[a]), h_foot=float(hs[b])))
    return out


def foot_cliff_row(stations, group, face_deg, field=30.0, min_wall=4.0, **kw):
    """A cliff row for an existing step: the path sits under the old top edge at the foot's height, and the floor is
    just wide enough to take the old slope in front of the wall away. Returns (row, path points, info)."""
    import numpy as np
    from scipy import ndimage
    st = [s for s in stations if s["h_top"] - s["h_foot"] >= min_wall]
    assert len(st) >= 2, f"{group}: no wall found along the guide"
    wall = float(np.median([s["h_top"] - s["h_foot"] for s in st]))
    sb = setback(wall, face_deg)
    pts = [tuple(np.round(s["p"] + (s["t_top"] + sb) * s["r"], 2)) for s in st]
    ys = ndimage.uniform_filter1d(np.array([s["h_foot"] for s in st]), 3, mode="nearest") + field
    width = max(round(float(np.median([s["t_foot"] - s["t_top"] for s in st])) - sb + 1.5, 1), 0.0)
    row = cliff_row(pts, [round(float(y), 2) for y in ys], width=width, group=group, face_deg=face_deg, **kw)
    return row, pts, dict(wall=wall, width=width, stations=st, skipped=len(stations) - len(st))


def lip_rows(stations, group, back=(1.5, 4.5, 7.5)):
    """Thin dirt (flat ground only) and a round grass base behind a wall's lip. Add irregular 0.5-1 m lip pieces after it."""
    import numpy as np
    lip = [tuple(np.round(s["p"] + (s["t_top"] - d) * s["r"], 1)) for d in back for s in stations]
    p3 = ", ".join(f"[{x:g}, {z:g}, 0]" for x, z in lip)
    # dirt, not topsoil: open ground stays light; dark ground only under water, in dry beds and under trees
    return [f'  {{ tool = "paint", material = "dirt", x = {lip[0][0]:g}, z = {lip[0][1]:g}, radius = 4, thickness = 0.3, hardness = 0.6, taper = true, slope_max_deg = 30, points = [{p3}], group = "{group}" }},',
            f'  {{ tool = "vegetation", kinds = ["grass"], x = {lip[0][0]:g}, z = {lip[0][1]:g}, radius = 5, hardness = 0.5, points = [{p3}], group = "{group}" }},']

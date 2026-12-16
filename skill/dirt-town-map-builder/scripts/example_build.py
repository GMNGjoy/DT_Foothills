"""End-to-end example: a 512 x 512 m map with hills, terraced red-ore and azurite faces, a river, a bog,
grass, trees, a spawn pad, a crusher pad and a Valley-style sell point. Copy this file and change it.

usage: python example_build.py <site_name> <out_folder>
The site name must match a site created in game with "New site" (its folder name).
Then: python check_site.py <out_folder>, look at preview.png, and copy the folder's files into
C:\\Users\\<user>\\AppData\\Roaming\\Dirt Town\\<steam id>\\sites\\<site_name>\\ on the game PC."""
import sys, pathlib
import numpy as np
from scipy import ndimage
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import dtmap as dt

name = sys.argv[1] if len(sys.argv) > 1 else "example_site"
out = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "out_" + name); out.mkdir(parents=True, exist_ok=True)
W = D = 512
site = dt.Site(name, W, D, z0=0, low=1.0, high=120.0)
R, C = np.mgrid[0:D, 0:W]

# ---- 1. terrain: rolling base + a southern ridge + two knolls ------------------------------------------
H = 12 + 10 * dt.fbm((D, W), 1, 6, 3) + 6 * dt.ridged((D, W), 2, 5, 4)
H += 55 * dt.gauss(R, C, 450, 260, 60, 220)          # southern ridge
red_zone = dt.gauss(R, C, 200, 400, 45, 70) > 0.35      # east knoll: red ore
blue_zone = dt.gauss(R, C, 120, 120, 40, 40) > 0.35     # north-west knoll: azurite, harder to reach
H += 30 * dt.gauss(R, C, 200, 400, 45, 70) + 45 * dt.gauss(R, C, 120, 120, 40, 40)
# terraces only where the ore is (faces carry the ore)
# (noise in the terrace input breaks up the outline: avoid concentric "wedding cake" rings)
warp = 5 * dt.fbm((D, W), 7, 4, 6)
for zone, step in ((red_zone, 6.0), (blue_zone, 9.0)):
    w = ndimage.gaussian_filter(zone.astype(float), 4)
    H = H * (1 - w) + (dt.terrace(H + warp, step, 0.35) - warp * 0.5) * w

# ---- 2. water: a river from the north-east corner to the west edge, and one bog -----------------------
H, river_mask, river_bed = dt.carve_river(H, [(505, 20), (380, 150), (300, 260), (160, 300), (0, 330)], width=6, bank=10, depth=2)
bog = (dt.gauss(R, C, 300, 300, 30, 45) > 0.5) & ~river_mask
H, bog_level = dt.carve_basin(H, bog, depth=2.2)

# ---- 3. pads: spawn, crusher and the sell point area (levelled in the heightmap) -----------------------
H, _ = dt.level_pad(H, 470, 240, 40)          # spawn
H, _ = dt.level_pad(H, 260, 400, 40)          # crusher, at the foot of the ridge
H, _ = dt.level_pad(H, 40, 470, 50)           # sell point area (south-west corner)
H = dt.write_heightmap(H, out / "heightmap.png", site)

# ---- 4. rows ---------------------------------------------------------------------------------------------
rows = dt.base_rows(site, [("clay", 15), ("dirt", 3), ("topsoil", 0.6)], heightmap_file="heightmap.png")
faces = dt.face_mask(H, 35) & ~ndimage.binary_dilation(river_mask | bog, iterations=8)   # not on river banks
rows += dt.paint_rows(site, dt.chain_strokes(faces & red_zone), "rusty_ore", depth=2.0, radius=2.0, group="map/ore/red")
rows += dt.paint_rows(site, dt.chain_strokes(faces & blue_zone), "blue_ore_2", depth=3.0, radius=2.0, group="map/ore/azurite")
water = river_mask | bog
no_tree = ndimage.binary_dilation(water | red_zone | blue_zone, iterations=6)
for c, r, s in ((470, 240, 40), (260, 400, 40), (40, 470, 50)):
    no_tree[max(r - s, 0):r + s, max(c - s, 0):c + s] = True
meadow = ~no_tree & (dt.slope_deg(H) < 20)
rows += dt.grass_rows(site, ndimage.binary_opening(meadow, iterations=2))
rows += dt.patch_rows(site, ndimage.binary_dilation(bog, iterations=12) & ~bog, ["heath"], group="map/ground/heath")
rows += dt.tree_rows(site, H, no_tree, coverage=0.33)
rows.append(dt.forest_floor_row(site, rocks=20))
rows += dt.boulder_rows(site, [(250, 430), (300, 425), (150, 160)])
rows += dt.pond_rows(site, H, bog, bog_level, group="map/water/bog")
rows += dt.river_rows(site, [(505, 20), (380, 150), (300, 260), (160, 300), (0, 330)], river_bed, H)
rows.append(dt.spring_row(site, 505, 20, rate=0.1))
for c, r, s, g in ((470, 240, 40, "spawn"), (260, 400, 40, "crusher")):
    rows += dt.thin_rows(site, c, r, s * 0.75, f"map/pads/{g}"); rows.append(dt.block_row(site, c, r, s, "gravel", f"map/pads/{g}"))
rows.append(dt.row("attachment", name="wheeled_crusher", x=260, z=site.z(400), yaw_deg=0, group="map/machines"))
# sell point: paved teardrop from off the south edge, feeder beside the loop, a gravel two-track toward the map
rows += dt.thin_rows(site, 40, 470, 38, "map/sell point")
rows += dt.road_rows(site, 0, dt.teardrop(edge=(40, 520), neck=(40, 492), centre=(40, 474)), "sell point truck road", layers="paved", grade=False, thin=False)
rows.append(dt.block_row(site, 72, 474, (22, 24), "roadmix", "map/sell point"))
rows += dt.loadout_rows(site, feeder=(72, 474, 270), trucks=[(37.4, 505, 180), (42.6, 505, 180)])
rows += dt.road_rows(site, 1, [(62, 450), (90, 425), (115, 405), (140, 390)], "sell point two-track (dead end)", layers="dirt", width=4, wear=0.95)

materials = ["sand", "gravel", "asphalt", "rock", "roadmix", "concrete", "duff", "topsoil", "dirt", "quartz",
             "quartz_gravel", "rusty_ore", "blue_ore_2", "clay"]
dt.write_site(out / f"{name}.toml", site, rows, materials, start=(470, 240))
dt.render_preview(H, (out / f"{name}.toml").read_text(), str(out / "preview.png"), site)
print(f"wrote {out}/{name}.toml ({len(rows)} rows), heightmap.png, preview.png")

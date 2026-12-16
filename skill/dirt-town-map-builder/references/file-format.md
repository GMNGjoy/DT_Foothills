# Dirt Town site file format (as used and verified, December 2026)

A site lives in `C:\Users\<user>\AppData\Roaming\Dirt Town\<steam id>\sites\<name>\`:

- `<name>.toml`: the recipe and settings (this is the file you write).
- Images referenced by rows (heightmap, cover, masks), placed next to the TOML.
- `<name>.overview.jpg` and `<name>.preview.jpg`: written by the editor when it saves. They are useful
  as free screenshots.

Game-provided sites (Valley, Flower Hill) live in the install folder and are not readable. Saves of
them (`...\<steam id>\saves\valley.2.save`) contain readable material names. Downloaded Workshop sites
(`...\<steam id>\workshop\<item id>\<name>.toml`) are the best reference for new row types: the
Hilly Hauls II map (item 3851263065) shows roads, a load-out, swamps, water, missions and machines.

Status tags: **[verified]** means seen working in game. **[seen]** means it appears in a working site, but
we have not tested our own use of it. **[guess]** means unconfirmed.

## Top-level layout

```toml
name = "my_site"
recipe = [
  { tool = "site_set", kind = "weather", season = "summer", wetness = 0 },
  { tool = "site_rect", rect = [0, 0, 1024, 1024] },
  ... rows run in order, later rows paint over earlier ones ...
]

[site]
materials = ["sand", "gravel", ...]     # every material used anywhere; 16 at most
cells = 512
cell_size = 0.25
base = 0.0
layers = [ { material = "dirt", thickness = 30, density = 1 } ]

[loadout]                               # one per site
feeder = "feeder"
trucks = ["hooklift", "hooklift_2"]

[field]
spacing = 10
height = 30                              # base the heightmap sits on: in-game height = heightmap + 30

[avatar]
position = [945.0, -188.0]
yaw = 0

[[large_loader]]
x = 937.0
z = -188.0
yaw_deg = 90

[dozer]
x = 953.0
z = -188.0
yaw_deg = 270
```

Keep `cells`, `cell_size` and `[field]` as the game wrote them. Map size comes from `site_rect`, not from `cells`.

## Materials

Full notes on the table, required materials and aliases: `materials.md`.

Known names: sand, gravel, asphalt, ice, snow, rock, roadmix, concrete, duff, topsoil, dirt, quartz,
quartz_gravel, rusty_ore (red ore / "ironstone"), blue_ore_2 (azurite), rusty_ore_2, clay. Others seen in
sites: moraine, heath, scrub, sand_bed, rockmix. **[verified]** More than 16 in `[site] materials`
is fatal ("the materials storage holds 16"). A row using a material missing from the table is fatal
("material 'x' is not in this site's table").

## Site and terrain rows

| Row | Example | Notes |
|---|---|---|
| site_rect **[verified]** | `{ tool = "site_rect", rect = [0, -896, 1024, 128] }` | Sets the map extent. Up to 1024 x 1024. |
| site_set weather **[verified]** | `{ tool = "site_set", kind = "weather", season = "summer", wetness = 0 }` | season: summer, fall, ... |
| site_set layers **[verified]** | `{ tool = "site_set", kind = "layers", materials = ["clay", "dirt", "topsoil"], thicknesses = [15, 3, 0.6], densities = [1, 1, 1], moistures = [0, 0, 0] }` | **Bottom to top.** |
| site_set open_edge **[seen]** | `{ tool = "site_set", kind = "open_edge", text = "off" }` | The editor adds it. Keep it. |
| view_set **[seen]** | `{ tool = "view_set", x = 520.6, z = 400.7, y = 466.9, yaw_deg = -6.0, pitch_deg = -35.6 }` | Editor camera at load. Use it to frame screenshots. |
| heightmap **[verified]** | `{ tool = "heightmap", x = 512, z = -384, size_x = 1024, size_z = 1024, file = "heightmap_1024_16bit.png", low = 1.0, high = 102.9 }` | 16-bit greyscale PNG, 1 px = 1 m, black = low and white = high. x, z are the centre. The editor re-saves it as `at = [x, z], sx = 0, sz = 0`. |
| cover **[verified]** | `{ tool = "cover", x = 512, z = -384, size_x = 1024, size_z = 1024, file = "cover_rows_1to6_rgb.png", materials = ["sand", "topsoil", "topsoil", "duff", "gravel", "rock"], thicknesses = [0.5, 0.3, 0.4, 0.4, 0.5, 1.0] }` | RGB PNG whose pixel values 1 to 6 pick a row. It lays a thin top material. It does **not** make grass. |
| forest_floor **[verified]** | see `dtmap.forest_floor_row()` | radius 0 = whole map, but the duff only lands under trees (stand mask). It also scatters rocks and raises hummocks of up to `rise_height` (we used 1.7 m). |
| site_set rocks **[verified in game, v88]** | `{ tool = "site_set", kind = "rocks", file = "rock_fields.png", count = 1200, half_min = 0.3, half_max = 1.4, sink = [0.15, 0.65], seed = 17 }` | `count` is rocks per hectare where the image is white (255); darker pixels throw proportionally fewer, black none. Same 1024 x 1024 layout as the heightmap. |
| raise / lower **[seen]** | `{ tool = "raise", material = "rock", x = 165, z = 578, radius = 104, hardness = 0.85, thickness = 1.48, brush = "t002_mountain", yaw_deg = 200, points = [[165, 578, 1.48]] }` | Adds or removes material. Brushes seen: t002_mountain, 019_terrace_smooth, 013_plateaus_talus, dome. |
| flatten **[verified, v109]** | `{ tool = "flatten", x, z, radius, hardness = 0.45, height = 23.35, weight = 1, points = [[x, z, 1], ...] }` | Absolute surface height, like water_level. The third point value is the weight. Comes after a `road` row to put the ground round its ends back. |
| noise, terrace, profile, field_move | seen in sites | not used yet |

## Paint, ground cover and foliage

| Row | Example | Notes |
|---|---|---|
| paint **[verified]** | `{ tool = "paint", material = "rusty_ore", x, z, radius = 2.0, thickness = 2.0, points = [[x, z, 0], ...] }` | Replaces material to `thickness` deep, at right angles to the surface (into a cliff face). Optional: `hardness`, `taper = true`, `slope_min_deg`, `brush`. |
| vegetation **[verified]** | `{ tool = "vegetation", kinds = ["grass"], x, z, radius = 22, hardness = 0.5, points = [[x, z, 0], ...] }` | kinds: grass, hay, heath, ditch, scrub, lawn, flowers. `brush = "splatter_blobs"` gives patches. |
| vegetation_thin **[seen]** | `{ tool = "vegetation_thin", kinds = [...], x, z, radius, hardness = 1, points = [...] }` | Clears ground plants (pads, roads). |
| tree_brush **[verified]** | `{ tool = "tree_brush", kinds = ["pine", "birch", "oak"], x, z, radius = 12, hardness = 0.5, strength = 0.5, seed, points = [...] }` | Optional `scale = [0.6, 1.4]`. |
| tree_thin **[seen]** | `{ tool = "tree_thin", kinds = ["pine", "birch", "oak"], x, z, radius, hardness = 1, seed, points = [...] }` | Clears trees (pads, roads, water). |
| rock_brush **[seen]** | `{ tool = "rock_brush", x, z, half = [0.8, 0.8, 0.8], seed, radius = 14, hardness = 0.5, strength = 0.03, size_on = true, half_min = 1, half_max = 2.4, sink = [0.15, 0.5], moss = 0.3 }` | Boulder fields: better than the global rocks row. |
| block **[verified loads]** | `{ tool = "block", material = "gravel", at = [x, z], sx = 40, sz = 40, height = 0.3, firm = true, layer = "top" }` | A flat slab of material on top: pads, feeder patch. |

## Water

| Row | Example | Notes |
|---|---|---|
| water_level **[verified]** | `{ tool = "water_level", x, z, radius = 12, height = <ground + 30 + depth> }` | Absolute height. It silently does nothing if below ground, which is why we saw no water for 4 versions. |
| swamp **[verified loads]** | `{ tool = "swamp", x, z, radius = 46, hardness = 0.5, height = 1.7, material = "topsoil", basin = 2.6, shore = 1, bed = 0.5, density = 0.4, tussock_radius = 0.5, tussock_height = 0.45, tussock_fraction = 0.06, sedge = "ditch", sedge_depth = 0.15, rim = "scrub", seed }` | Relative to the ground. It digs a mud basin with sedge, tussocks and a rim. Fill it with water_level. |
| water_pour **[seen]** | `{ tool = "water_pour", x, z, radius = 6, hardness = 0.5, thickness = 0.002, points = [[x, z, 0.002], ...] }` | A recorded hand pour. The third value is the amount per point. |
| spring **[verified loads]** | `{ tool = "spring", x, z, radius = 4, rate = 0.02 }` | Continuous source. |

## Roads, sell point, machines

```toml
{ tool = "road", id = "edit:0", layers = "paved", grade = false, width = 6, margin = 6, smooth = 20, firm = false, points = [[x0, z0], [x1, z1]], group = "..." },
{ tool = "node_extend", id = "edit:0", at = [x1, z1], to = [x2, z2] },      # one per extra point
{ tool = "road_wear_set", id = "edit:1", wear = 0.7 },                     # worn dirt look
```

- **[verified]** Roads build, and the game plants power poles along them automatically (every 10 m).
  `layers`: "paved" or "dirt". `grade = true` cuts and fills the road into the terrain.
- Truck road (Valley and Hilly Hauls style): a paved road enters from just off the map edge (start the
  first point a few metres outside the rect), runs to a teardrop turnaround loop about 26 to 30 m across,
  and returns beside itself (lanes 3 m apart). The feeder sits on a packed patch beside the loop with its
  conveyor over the road.
- Load-out **[verified loads]**:
  ```toml
  { tool = "machine", name = "feeder", x, z, yaw_deg = 90, locked = "The load-out runs itself" },
  { tool = "machine", name = "hooklift", x, z, yaw_deg = 0, locked = "The load-out's truck" },
  { tool = "machine", name = "hooklift", x2, z2, yaw_deg = 0, locked = "The load-out's truck" },
  { tool = "spawn", machine = "hooklift", x, z, yaw_deg = 0, carried = "tipper" },
  { tool = "spawn", machine = "hooklift_2", x2, z2, yaw_deg = 0, carried = "tipper" },
  ```
  plus the `[loadout]` table.
- Other machines **[seen]**: `{ tool = "machine", name = "excavator" | "hauler" | "compactor" | "dirtbike" | "truck", x, z, yaw_deg }`,
  `{ tool = "spawn", machine = "truck", x, z, yaw_deg, forward_station = "hitched", own = "owned" }`,
  `{ tool = "attachment", name = "wheeled_crusher" | "breaker" | "planing_bucket" | "rock_claw", x, z, yaw_deg }`.
- Names the player sees (game text): `truck` = pickup truck, `forward_station` = the forward station, a trailer only the truck can tow
  (hitched with the `spawn` row above), `hauler` = articulated hauler, the dump truck, `dirtbike` = dirt bike, `large_loader` = large wheel loader.
- Props: `{ tool = "prop", name = "marker_post", x, z, yaw_deg }`.

## Rows proven on the ore pit build (v66 to v75)

| Row | Example | Notes |
|---|---|---|
| heightmap, wider range **[verified]** | `{ tool = "heightmap", x = 512, z = -384, size_x = 1024, size_z = 1024, file = "heightmap_1024_16bit.png", low = -16.0, high = 102.9 }` | `low` may be negative. Re-encode the PNG: value = (height - low) / (high - low) * 65535. Lowest surface = low + 30 + cover. |
| cliff with an ore body **[verified]** | `{ tool = "profile", kind = "cliff", layer = "ground", width = 4.7, height = 0, margin = 3, side = "right", face_deg = 80, offset = 0, floor_relief = 0.3, floor_scale = 18, round = 0, keep_vegetation = true, rock_back_deg = 75, rock_cover = 0.6, rock_material = "blue_ore_2", rock_shelf = 5, rock_depth = 2, relief = 3.0, relief_scale = 10, seed = 1, points = [[x, z, floor_y], ...] }` | Any site material as `rock_material`. Bare on the face up to the lip. One row never spans a gap. |
| row filters **[verified]** | `slope_min_deg = 40`, `slope_max_deg = 45`, `height_min = 31.3`, `height_max = 31.3` | On paint and plant rows. Game heights. |
| brush keys **[verified]** | `brush = "rough_fbm", yaw_deg = 120, jitter = 0.7` | On paint and plant rows. `soft` for full cover. |
| drain spring **[verified]** | `{ tool = "spring", x, z, radius = 5, height = -1000 }` | Takes water inside its disc. |
| rock brush **[verified]** | `{ tool = "rock_brush", x, z, half = [0.8, 0.8, 0.8], seed = 7300, radius = 3.0, hardness = 0.5, strength = 0.4, size_on = true, half_min = 0.3, half_max = 1.3, sink = [0.15, 0.5], moss = 0.3, group = ".." }` | One point per row. Radius 1.5 to 5 with strength 0.25 to 0.7 gave about one to two boulders a row. |
| single tree **[verified]** | `{ tool = "tree", x, z, species = "birch", scale = 1.1, group = ".." }` | pine, birch, oak. No forest floor. |
| tree thinning **[verified]** | `{ tool = "tree_thin", kinds = ["pine", "birch", "oak"], x, z, radius = 2.5, hardness = 1, seed = 1, points = [[x, z, 0], ...] }` | Must sit before the `forest_floor` row to keep the ground from rising. |
| rock field setting **[verified in game, v88]** | see `site_set rocks` above | The fast way to place many rocks: 1,595 rocks in 2 ms. Most come out near `half_min`. Without `moss` they are bare grey; `moss = [0.1, 0.5]` gives them mossy tops (verified in v89). Keep the rock brush for a few hundred big ones. |

## Missions, flyover

`task_add`, `mission_set` and `ride_key_add` rows **[verified]**: full forms, rules and kinds in `missions.md`.

## Other rows used on a finished map

| Row | Example | Notes |
|---|---|---|
| smooth **[verified]** | `{ tool = "smooth", x, z, radius = 3, hardness = 0.5, weight = 0.3, points = [[x, z, 0.3], ...] }` | After `flatten` strokes, to take out 2 cm ripples. |
| attachment **[verified loads]** | `{ tool = "attachment", name = "pipe_small", x, z, yaw_deg = 84 }` | Also `wheeled_crusher`, `rock_claw`, `breaker`, `planing_bucket`. `pipe_small` = the "Small creek pipe" culvert. |
| profile cliff | see `cliffs.md` | The only way to make walls. Kinds scarp, ramp, ridge, valley, lode, pillar exist; scarp loaded but looked worse. |
| erode / weather | `{ tool = "erode", x, z, radius, hardness, count, seed }`, `{ tool = "weather", x, z, radius, hardness = 0.5, passes = 50 }` | Load, but slow loading badly; add only at the end of development. |

## The `group` field

Any row can carry `group = "Map/area/name"`. The editor uses it to organise the history. Give every
generated row a group so the person can find and undo pieces in the editor.

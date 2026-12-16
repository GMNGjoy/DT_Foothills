---
name: dirt-town-map-builder
description: Design and build any custom map (site) for the game Dirt Town (Skyturns, Steam app 5275590) from a short or spoken description, by generating the site's TOML recipe, heightmap and images, writing them into the game's sites folder, and checking the result in the editor. Covers terrain, cliffs with relief, flowing water, materials, forests and foliage, the sell point, quartz pillars and missions. Use when someone asks to make, change, fix or test a Dirt Town map, site or level.
---

# Dirt Town Map Builder

Turn a plain description ("boggy foothills with a river, hard-to-reach azurite, one sell point") into a playable
Dirt Town site. The editor is visual only, so everything is built by writing the site's files with a generator script,
then loading the site in the editor and looking. Everything here was learned on a real 1 km map (136 versions,
Dec 2026); that map appears only as worked examples. Read the topic file before touching that system.

## What the person needs

- Dirt Town on a PC linked to Claude, with `...\AppData\Roaming\Dirt Town` (or the site's folder) connected. Always name
  the machine and the full folder you write to.
- An empty site made **in the game** with "New site". The game never lists a folder you create yourself.
- Screen control approved once per session if you are to take editor screenshots (`references/machines-and-tools.md`).

## Workflow

1. **Brief.** Ask only what changes the build, one question at a time as choices: size (max 1024 x 1024 m), height
   range, landforms, which ores (ironstone `rusty_ore`, azurite `blue_ore_2`), granite (`rock`), quartz pillars, water
   (rivers, lakes, bogs; flowing or blocked for missions), sell point and spawn, the obstacles on the way, missions,
   season. Never guess; if an answer is ambiguous, ask again with named options.
2. **Plan on paper.** A top-down plan (contours, sell point, spawn, ore, water and its flow order, haul routes with
   distances, obstacles). "Exists" and "proposed" in separate labelled panels. Get a yes. See
   `references/design-guide.md`: maps fail on challenge, not looks.
3. **Generate.** One generator script per version, reading the last approved version and writing a new folder
   (`site_v1`, `site_v2`...). Start from `scripts/example_build.py` and `scripts/dtmap.py`; walls via `scripts/dtcliff.py`.
   Give every row a `group = "Map/area/what"`. One system per version.
4. **Check before writing.** `python scripts/check_site.py <folder>` (16-material cap, missing materials, upside-down
   layers, task id order, mission order). Trace water, check paint and grass coverage, render a preview.
5. **Write.** Compare the live file's size and time with your last write first; the editor re-saves and adds rows
   (`view_set`, `open_edge`). Carry them over.
6. **Test in the editor** (`references/editor-testing.md`): one load, all screenshots in that pass, Run for water,
   leave WITHOUT saving, quit the game. Read `dirttown.log`. State predictions before, report what the screen shows after.
7. **Iterate in small steps** from the last approved version. Restate what will and will not change before big edits.
8. **Archive** each signed-off version, its generator, previews and editor shots in Git.

## Core facts (details in the topic files)

- Coordinates: x east, z south; heightmap 1 px = 1 m; with `site_rect = [0, Z0, W, Z0 + D]`, column = x, row = z - Z0.
- **Game height = heightmap + `[field] height` (30) + the cover layer at that cell** (+ up to ~1.7 m under forest).
  `water_level`, `flatten`, cliff paths, task heights and flyover y are absolute; `swamp`, paints, graded roads are relative.
- Soil layers are listed bottom to top. `[site] materials`: 16 at most, every used material listed, plus the ones the
  game requires (ice, snow, topsoil, roadmix, quartz_gravel with quartz; asphalt and concrete kept).
- Recipe rows run in order, but paint acts on the finished ground, cliff faces included.
- Nothing flows in the editor until Run is ticked.

## Topic files

| System | File | The rule people forget |
|---|---|---|
| Cliffs, walls, terraces, steps | `references/cliffs.md` | Cliff tool only; relief = "erosion"; face 76 smooths lips; taper ends with short rows; never span a gap |
| Water | `references/water.md` | Always downhill; start water covers the basin; the map edge needs a slope or drains; prove with Run |
| Materials and ground | `references/materials.md` | 16 slots; required materials; `blue_ore` is ironstone; merge look-alikes (clay into dirt); remove dark ground at source |
| Forests, single trees, foliage, rocks | `references/trees-and-foliage.md` | Long forest strokes replace 10-20 trees each; forest floor raises ground; round grass base, irregular everything else, separate passes |
| Sell point, spawn, pads | `references/sell-point.md` | One load-out; U or teardrop road off the edge; raised dump pad at the hopper; make the way there hard |
| Missions and flyover | `references/missions.md` | Task ids count up in row order site-wide; mission_set after its first task; `island` for filling, `blown` for digging |
| Quartz pillars | `references/quartz-pillars.md` | Raise in the heightmap, solid quartz paint, `quartz_gravel` listed; size follows effort |
| Editor test pass | `references/editor-testing.md` | One load, leave without saving, quit; delete test maps while the game runs (Steam Cloud) |
| Row reference | `references/file-format.md` | Every row form used, with status tags |
| Design and quality bar | `references/design-guide.md` | Challenge from the route; the default look rules |
| Machines and folders | `references/machines-and-tools.md` | Paths, the log, staging files, computer use |
| History | `references/learnings.md` | The first map's log: why each rule exists, with numbers |

## Scripts

- `scripts/dtmap.py`: terrain helpers, masks to strokes, row builders, heightmap and TOML writing, preview.
- `scripts/dtcliff.py`: cliff rows, setback, side of travel, tracing an existing step, lip rows.
- `scripts/example_build.py`: a small complete map, end to end. Copy it and change it.
- `scripts/check_site.py`: validates a site folder before it goes to the game.

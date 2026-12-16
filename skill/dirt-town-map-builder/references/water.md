# Water that flows (and stays where it should)

Water in Dirt Town only moves over terrain. Every water feature is: a shape in the ground (heightmap, `swamp`, cliff
rows), start water (`water_level`), sources (`spring`) and sinks (drain springs, or a slope off the map).
Design it in the generator, trace it, then prove it in the editor with Run.

## Heights

- `water_level` and `flatten` heights are **absolute**: heightmap + `[field] height` (usually 30) + the cover layer's
  thickness at that cell (read it from the cover image per cell; never one number for the whole map). A level below the
  ground silently does nothing (four versions of one map had no water because of this).
- `swamp`, graded roads, paints and `block` are relative to the ground.
- `forest_floor` raises ground under tree stands by up to `rise_height` (we used 1.7 m), so beds and pools near trees
  sit higher than the files say.

## The rows

```toml
{ tool = "water_level", x, z, radius = 9, height = 47.0 },                       # start water, absolute
{ tool = "spring", x, z, radius = 4, rate = 2.5 },                               # source, rate in m3/s
{ tool = "spring", x, z, radius = 1.5, height = -1000 },                         # drain: takes water in its disc
{ tool = "swamp", x, z, radius = 46, hardness = 0.5, height = 1.7, material = "duff", basin = 2.6, shore = 1, bed = 0.5,
  density = 0.4, tussock_radius = 0.5, tussock_height = 0.45, tussock_fraction = 0.06, sedge = "ditch", sedge_depth = 0.15, rim = "scrub", seed = 1 },
{ tool = "site_set", kind = "open_edge", text = "on" },                          # "on" or "off"
```

## Rules that came from failures

- **Always downhill.** Trace every channel on the final heightmap: no uphill stretch anywhere. Find the ground's own
  low line by tracing water on the untouched ground first, and run long streams along it.
- **A bed that is only cut fails where it crosses a slope**: there is no bank on the downhill side. Run cascades down the
  fall line, and give a crossing bed a low bank (0.5 to 0.7 m).
- **Fill every hollow in the generator** (priority flood from the map edges): know each hollow's spill level and which
  hollow it spills into. Require the order you designed (pool, pool, ..., lake, outlet, map edge).
- **A `water_level` disc only wets cells inside its radius.** Lay start water over the whole basin plus ~10 m on a tight
  grid (6 m spacing, radius 9) and check coverage, or the lake pours into dry recesses at Run and drops.
- **Place a pool 0.25 m above its outlet sill** so it spills from the first moment and the beds below start wet.
  Water placed well above its outlet surges at load.
- **A standing lake in a closed hollow** needs no spring: choose a level below the spill point and below the level where
  it would reach the next hollow (one held 47.00 m through two Runs).
- **Flow rates that read well:** creek 2.5 m3/s, river 5, hillside stream 1.5 (0.2 to 0.3 m deep in a 3.2 m bed).
  0.3 m3/s did not register. Say how long filling takes (5,100 m2 rises 1.8 cm/min on 1.5 m3/s).
- **The map edge does not drain by itself, even with `open_edge = "on"`.** A level opening, a crater and a sheer drop at
  the edge all held water like a wall. What works: ground that slopes evenly down to the edge, or small drain springs on
  the outer lip (`x = 1`, `radius = 1.5`, `height = -1000`, every 3 m). With `open_edge` off, an outflow backs up.
- **Keep drains small** (radius 1.5 to 5). Radius 4 to 6 m reached through a ragged wall and emptied a pit that should
  have stayed full. 16 drains added ~6 s to loading.
- **A dam alone blocks nothing** when the basin below is the lowest ground: water goes round. A blockage needs
  somewhere else for the water to go (a drain spring in a side pit behind a lip, or a way off the map).
- **Blocked water for missions:** leave a plug of dirt (or a granite wall) in the channel, with a small drain pit just
  upstream so the source does not overtop it. The player digs or blasts the plug; a `blown` task can track it
  (see missions.md).
- **An island task needs a closed lane of deep water** round the spot (0.75 m wide failed, 1.25 m worked; build 3 m+).
- **Trees near water:** keep forest rows 13 to 20 m back from beds and pools, `tree_thin` within ~8.5 m of a bed in a row
  BEFORE `forest_floor`, and use single `tree` rows right on the banks (few, spaced; see trees-and-foliage.md).
- Water objects: the attachment `pipe_small` ("Small creek pipe") places a culvert pipe the player can use; whether water
  runs through a pipe placed by the file was not tested.

## Look

- Streams: smooth traced curves (not chains of circles), meanders, varied width and depth, banks eased into the land.
- Beds: dark mud (duff) fading to grass at the banks; dry beds keep duff at least 0.5 m deep. No sand on streams.
- Lakes: sand only as a beach band at the top water level (about 1 m below to 0.5 m above), irregular strokes of radius
  ~4.3 m at irregular places. A `height_max` on paint fades out below its value: let sand run on under the grass
  (limit 0.8 m above the water) and plant grass back over it, or a bare red strip shows.
- Bogs: `swamp` basins (relative), filled with `water_level`, sedge and tussocks, heath and scrub rims.
- Half-buried boulders at the water's edge (`rock_brush`, `half_min` 1.1 to 1.5, `half_max` 1.9 to 2.6,
  `sink = [0.5, 0.9]`), never in an outlet.

## Proving it

1. Generator: priority-flood trace, coverage check for start water, predicted levels written down.
2. Editor: read the water once after load, tick **Run** in the bottom bar (nothing flows until then), wait 3 to 6 minutes,
   read again. A "dry stream" in a pass without Run means nothing. Say in the notes whether Run was on.
3. For totals: from PLAY, F8 writes a dump; `metrics.json` has the map's total `water` once a second, and `state.txt`
   has each task's state and progress.

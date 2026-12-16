# Cliffs, walls and steps: the cliff tool with relief

Every cliff, terrace wall, granite wall, ore wall and dirt step is made with the game's own cliff row
(`tool = "profile"`, `kind = "cliff"`, the editor's SHAPES > profile tool). Never build a wall from a step in the heightmap
plus stacked paint rows: in game that reads as horizontal stripes and stair-stepped edges ("looks more like a glitch").
Library: `scripts/dtcliff.py` (`cliff_row`, `setback`, `right_of_travel`, `trace`, `foot_cliff_row`, `lip_rows`).

## The row

```toml
{ tool = "profile", kind = "cliff", layer = "ground", width = 10.5, height = 0, margin = 3, side = "right",
  face_deg = 76, offset = 0, floor_relief = 0.2, floor_scale = 19, round = 0, keep_vegetation = true,
  rock_back_deg = 70, rock_cover = 0.5, rock_material = "rock", rock_shelf = 8, rock_depth = 2,
  relief = 1.1, relief_scale = 5.8, seed = 62014,
  points = [[16.21, -626.18, 72.51], [19.57, -624.01, 72.52], ...], group = "Map/area/wall 3" },
```

How it behaves (game text and loads, verified):
- The path is drawn at the **foot, at floor height**. Heights are absolute game heights (heightmap + `[field] height`
  + the cover layer at that spot). Each point may carry its own floor height.
- The wall has no height of its own: it rises from the path at `face_deg` (45 to 89.5) **until it meets the ground**.
  To get a wall of height h with its top edge on a line, put the path `h / tan(face_deg)` (+0.5 m) in front of that line
  (`setback()`).
- The floor lies on `side` of the direction of travel and is `width` m wide (0 = wall only). With x east and z south,
  "right" of travel: heading west = north, heading east = south, heading south = west, heading north = east.
  Order the points so the low side is on the right (`right_of_travel()`).
- `width` is one value per row. The floor is flat at the path height: where it stands above the ground it FILLS
  (builds a shelf); where it is below it cuts. Set each point to the ground height at the floor's outer edge (+~0.05 m),
  or the floor ends in a ridge or a trench.
- The cliff row's wall stands at the OLD top edge; the old slope in front becomes its floor. Give the floor more width
  than the old slope's depth, or smooth grey lumps of old slope stay at the foot.
- `margin`: metres past each end over which it blends into the ground. It does NOT taper the wall height (see below).
- `keep_vegetation = true` keeps plants on the floor and behind the lip; the wall itself is always bared.
- `round` needs a run-out measured in the editor (`runout_for`); without it use `round = 0`.
- Out-of-range values are clamped and logged ("edit log: a cliff row's ... clamped"), not fatal.

## Relief ("erosion")

When a person says "erosion" on a wall they usually mean the row's **relief**: `relief` = depth of the face's
undulation in metres, `relief_scale` = spacing in metres (>= 0.5), `seed` repeats the pattern. `floor_relief` and
`floor_scale` do the same for the floor.

Values that were liked:
- Granite and rock walls 10 to 15 m: relief 0.8 to 1.6 m every 6 to 8 m (random per wall between those).
- Terrace walls 2 to 3 m: relief 0.7 to 1.1 m every 3.5 to 5 m. A reference map used 1.5 m every 4 m.
- Dirt steps 4 to 8 m on an open hill: relief 0.5 m every 6 m. 0.8 m every 5 m gave deep vertical gullies.
- Relief 0 removes big vertical streaks but leaves the face looking flat.
- Relief cuts BACK from the drawn edge: 3 m relief makes recesses 3 to 6 m behind it. Water and plants laid from the
  heightmap's outline must reach past the edge.

The game's separate `erode` (droplets) and `weather` rows load, but they look like the wall's own roughness, strip
plants in their discs, and slow loading badly (9 s to 108 s on one map). Keep them out during development; if wanted,
add them once at the end, then re-grass what they touched.

## Smooth lips: face angle, not relief

A jagged, sawtooth top edge is fixed by a **lower face angle**, not by lower relief (one change per wall in one load):
82 to 76 (or 85 to 80) gave smooth lips with or without a relief change; relief 1.5 to 0.6 alone left the sawtooth.
Default to `face_deg = 76` (80 for steep granite). A lower angle moves the top edge back by
h x (cot new - cot old), 0.4 to 1.4 m on 10 m walls, so re-lay lip planting there. Walls running diagonally to the
1 m grid are the most prone to a sawtooth lip.

## Tapered ends

A single row ends in a blunt full-height cut. To taper a wall into the hill: one full-width middle row plus, at each
end, about 8 short rows (2.5 m each) whose width falls from 7/8 to 1/8 of the full width, each with its floor at the
ground height of its own outer edge. The wall falls with the width in steps under 1 m. Do not raise the floor at the
ends instead: a floor above the ground fills and builds a shelf.

## Never span a gap

One row's line runs straight across any gap in its points and cuts along it. Where a wall must be left alone (a notch,
an outflow, a waterfall, a ramp), end the row and start a new one. Have the generator fail if any row's line crosses a
protected spot. (A row crossing an overflow notch cut it 4 to 6 m too deep and the lake ran out.)

## Material of the face

- **Rock / granite / ore wall:** `rock_material` lays the wall as a body of that material, bare on the face and
  sinking under the soil behind the lip (`rock_back_deg` 30 to 85, `rock_shelf` 0 to 30, `rock_depth` 0 to 30,
  `rock_cover` soil over it). Read back: red ore 8 m, azurite 14.8 m thick behind the lip. Any site material works.
- **The body is bare right up to the lip.** To hide ore under a water line or behind a plain band, paint a cap of
  another material on the face above a height (`height_min`, `slope_min_deg`) and the ore only below it (`height_max`).
- **Paint rows act on the finished ground, cliffs included,** wherever they sit in the recipe. A broad ground paint
  will recolour faces (clay strata on "granite"). Any material wanted ON a face is painted on the face itself, last,
  along the wall band every 0.7 to 1 m, from 2 m out on the floor side to the top edge line, 4 m past both ends, with
  `slope_min_deg` (40 to 50) so it stays off the level ground. Nothing else may be painted across a face.
- Face rock paint creeps 1 to 4 m onto the tread. Fix: right before lip planting, paint 0.3 m of dirt with
  `slope_max_deg = 30` along the lip, then plant grass on it.
- Dirt-faced steps: no rock keys; paint dirt on the face only (slope > 50) and keep the face strip clear of plants.

## Recipe order

1. Ground and base grass (broad).
2. Cliff rows (after the ground, BEFORE the forest rows if trees should grow on the steps; see trees-and-foliage.md).
3. `tree_thin` on floors and wall strips, then the forest rows, then `forest_floor`.
4. Face paint, a narrow plant clearing on the face only, lip dirt + lip grass (0.5 to 1 m irregular brushes; see
   trees-and-foliage.md).

Grass laid AFTER the cliff rows with big brushes runs down the faces. A little grass on a face is fine; a green face is not.

## Steps across an open hill (a worked recipe)

- Smooth the hill broadly (gaussian sigma ~9 m) and lay each step's path on a contour of the smoothed hill. Raw contours
  hook round small noses and give 0 to 11 m walls along one row; hand-draw where even the smoothed contour hooks.
- Space steps by wall height plus tread rise: each step's top contour = the one below + its own wall + ~4 m. Search the
  floor width for the wanted median wall height.
- Treads slope gently DOWN toward their lip, never up; no ridge or trench at the wall foot.
- To block a straight drive up, end each step short of the hill at alternating ends so the way up zigzags.
- Keep new rows 14 m or more from existing cliff rows.

## Terraces and mesas

- Grow landforms out of existing hills, irregular outlines, steps matching the map's scale; no concentric
  "wedding cake" rings on flat ground.
- Close stacked steps can be combined into one taller face. Vary heights and relief per wall within a range.
- Ore benches: ore as `rock_material` on chosen walls, plain dirt or granite stretches between, ragged joints.
- To force blasting, close every ramp with a granite (`rock`) wall.

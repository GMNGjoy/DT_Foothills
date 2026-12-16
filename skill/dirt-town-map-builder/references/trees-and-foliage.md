# Trees and foliage: forest brush strokes, single trees, ground plants

## Forest brush strokes vs single trees

Single `tree` rows cost one record each and load time; one map hit 1,298 of them and a 13 MB recipe. The fix that
kept the look: **a few long forest brush strokes, each replacing 10 to 20 trees.**

```toml
{ tool = "tree_brush", kinds = ["pine", "birch", "oak"], x, z, radius = 4, hardness = 0.5, strength = 0.9, seed = 7,
  scale = [0.6, 1.4], points = [[x0, z0, 0], [x1, z1, 0], [x2, z2, 0], ...], group = "Map/hill/forest r4" },
{ tool = "tree", x, z, species = "birch", scale = 1.1, group = "..." },
```

- A stroke is ONE record with one radius and many points (A to B to C ...). Never one stroke per tree: that solves
  nothing. Gather runs by width: one record per brush radius.
- Fit the radius to the ground: 2 m on narrow terrace steps, up to 6 m on wide ground; run along the middle of the band
  where the trees should stand, points ~3.5 m apart.
- Strength sets density: 0.9 for steps that should look full; an obstacle forest is dense (0.75 to 0.95). 0.5 reads thin.
- Strokes alone can come out thinner than hand-placed trees on narrow steps. Check by counting trees on one step in the
  editor against the old version, then add a few single trees at the old spots (one hill: 513 singles became
  10 strokes + 97 singles, signed off). Map-wide 1,298 singles became 299.
- Use single trees only where a stroke cannot go: right on a stream bank, a narrow step, a few in front of a straight
  forest edge (mixed kinds hide the line), or where the ground height must not rise.
- Species: oak and birch in lowlands, pine on steep or high ground, all in random clumps; ~33 % coverage reads "medium".
- Under 200 single trees on a 1 km map is a good target.

## Order: walls, thinning, forest, forest floor

- **Cliff rows that should carry trees go BEFORE the first forest row.** Trees planted and then re-cut by a later wall row
  do not survive. The order of wall rows and forest rows changes what grows on the steps; forest on terrace floors with
  the walls showing between is fine.
- `tree_thin` (clearing) rows go BEFORE `forest_floor`, or the rise under the removed trees stays as a rim.
- New forest strokes go after older clearing rows (or the clearing removes them) and before `forest_floor`.
- Keep a narrow (1.5 m) clearing strip along each wall line so faces stay open.

## The forest floor row

One `forest_floor` row (radius 0 = whole map) lays duff, topsoil, heath, scrub, hummocks and rocks under every stand
that grew from `tree_brush`, and **raises the ground** up to `rise_height` (1.7 m here). It reaches several metres
past the trees (topsoil to ~12 m out on an open hillside, ground 0.5 to 1.1 m higher). Consequences:
- Keep forest rows 13 to 20 m from beds, pools and anything whose height matters.
- A path beside a forest needs, after `forest_floor`: `flatten` to plan height, `smooth`, `paint` dirt 2 m thick (takes the
  topsoil out), then grass. Stop the height work where the trees begin, or red dirt shows under them.
- Single trees bring no forest floor one by one, but a group of ~10 within 7 to 16 m of a spot raised it ~1.5 m and laid
  duff. Where a height matters keep singles 14 m from the spot and 13 m apart.
- To put dirt under a rim forest's gaps, paint the whole strip before `forest_floor`; it lays forest floor back where
  trees really stand.

## Ground plants (vegetation rows)

```toml
{ tool = "vegetation", kinds = ["grass"], x, z, radius = 22, hardness = 0.5, points = [[x, z, 0], ...] },
{ tool = "vegetation", kinds = ["scrub"], x, z, radius = 1.4, hardness = 1, strength = 1, brush = "rough_fbm", yaw_deg = 120, jitter = 0.7, points = [[x, z, 0]] },
{ tool = "vegetation_thin", kinds = ["grass", "hay", "heath", "ditch", "scrub", "lawn", "flowers"], x, z, radius, hardness = 1, points = [...] },
```

Kinds: grass, hay, heath, ditch (sedge), scrub, lawn, flowers. Brush keys on plant and paint rows: `brush`
(e.g. `soft`, `rough_fbm`, `splatter_blobs`), `yaw_deg`, `jitter` 0..1. Filters: `slope_min_deg`, `slope_max_deg`,
`height_min`, `height_max`. Slope limits leave steep ground bare: use them only where a face must stay clear.

### The recipe that passed review

1. **Grass base everywhere:** long soft round strokes, radius ~22 m, rows ~28 m apart, over every meadow. Small blobs
   leave bare brown ground ("bare rock" to a player). Round grass on grass cannot read as round, so **keep the round grass
   base** under everything; swapping it for patchy irregular pieces left bare rock strips and red patches.
2. **Never round, same-size brushes for anything else.** Lawn, scrub, heath, flowers and hay show circles. Use irregular
   brushes, a different shape, size, angle and jitter per stroke, layered: a solid base, ragged passes over it.
3. **Separate passes, one kind each** (scrub, then hay, then flowers), layered so it feels natural.
4. **Edges and lips:** small irregular brushes 0.5 to 1 m along every cliff lip and wall foot: mostly grass, ~12 % lawn,
   ~8 % scrub, with gaps; scrub at wall feet 20 to 40 % on granite. Grass must reach the lip; a little on a face is fine.
5. **Open-field scatter:** light but visible needs more than a plan suggests. 300 clumps over 131,000 m2 read as
   "almost nothing"; ~1,200 clumps (1 to 5 irregular strokes each, 0.5 to 2.5 m, at strength 1, in drifts where a slow
   noise is high) read right. Fields = not near trees, water, swamps, rock fields, cliffs, pads, roads; slope < 25 deg.
6. **Hay as sparingly as possible.** It is the plant reviewers notice first.
7. **Cover over dark patches:** heath strokes (rough_fbm, hardness 0.85 to 1) on a 3 m grid, kept with a chance falling
   from 95 % at the trees to 25 % at 18 m out, so forest heath fades into the patch. Hardness 0.5 to 0.8 planted too sparse.

### Overlap and replant rules

- Single soft strokes of 1.1 m did not show beyond ~0.6 m: for fill use radius 2 m every 0.9 m.
- Soft grass runs out before its full radius: plant ~3 m past everything that `flatten`, `smooth` and `paint` touched
  (count grass at 60 % of its radius), or a bare red rim stays.
- Every paint, flatten, clearing or erosion disc strips plants: re-grass it at meadow density.
- Clearing farther than the pad's paint reaches leaves a ring of bare reddish dirt. End the paint where the clearing ends,
  then plant ragged grass over the edge.
- Some red flecks are in the ground, not the plants: extra grass passes will not hide them. Fix the ground.

## Rocks

- Many small rocks: `site_set kind = "rocks"` with a field image (`count` = rocks per hectare at value 255; total =
  sum(value)/255 x count / 10,000). Global counts without an image litter the whole map.
- A few hundred big ones: `rock_brush` rows (one point each, radius 1.5 to 5, strength 0.25 to 0.7 gives 1 to 2 boulders).
  1,431 rock_brush rows added 46 s to every load. `moss = [0.1, 0.5]` gives mossy tops.
- Rock fields belong downhill of cliffs and across easy corridors (they are obstacles), not spread evenly.

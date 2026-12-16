# Quartz pillars

Quartz pillars are columns the player drills and blows up with dynamite; a `blown` task per pillar makes it a job.

## Building one (verified on 8 pillars)

1. **Shape in the heightmap.** A column with a ragged outline: radius = width/2 x (1 + sum over k in 2, 3, 5, 7 of
   amount/k^0.7 x U(-1, 1) x cos(k theta + phase)), amount ~0.22. Crown = top height minus 0.6 m of rounding toward the
   edge, plus 0.15 m noise. Blend the sides over ~1.6 m (smoothstep) and only ever raise ground (`max`).
   Top = max(ground mean + height, ground max + 12). **Check it stays under the heightmap's ceiling** (`high`): a pillar
   on a summit 2 m below the ceiling would be 2 m tall. Raise `high` and re-encode, or pick a shoulder.
2. **Rows**, placed at the END of the ground work (later ground re-lays would cover the quartz):
   ```toml
   { tool = "tree_thin", kinds = ["pine", "birch", "oak"], x, z, radius = <width/2 + 3>, hardness = 1, seed, points = [[x, z, 0]] },
   { tool = "vegetation_thin", kinds = ["grass", "hay", "heath", "ditch", "scrub", "lawn", "flowers"], x, z, radius = <width/2 + 1.2>, hardness = 1, points = [[x, z, 0]] },
   { tool = "paint", material = "quartz", x, z, radius = <width/2 + 0.8>, thickness = <radius + 0.4>, points = [<centre, 4 points 0.8 m out, 8 points on a ring of width/3>] },
   ```
   The quartz paint goes in sideways from the faces, so thickness > radius makes the column solid quartz.
3. `quartz` in the material table needs `quartz_gravel` too (materials.md).
4. The task: `kind = "blown"`, a square rect ~2.3 x the paint radius, `material = "quartz"`, `height` = the pillar's base
   game height, `share = 0.9` (done when nine tenths are gone). See missions.md.

Sizes used: 6.5 to 7.5 m wide, 12.5 to 14 m tall for hard-to-reach pillars; an easy one shorter (8.5 m) or thinner
(4.8 m wide). Removing a pillar: fill its footprint with a smooth membrane from the ground around it (Laplace fill over
radius 7, ring 7 to 9 m) and drop its quartz paint row.

## Placing them

- **Spread them out and make each one a trip**: hard-to-reach spots (middle of a bog, a mountain shoulder, a mesa top
  ringed by granite, a plateau above steps), or far from the sell point so the quartz must be trucked far.
  Never next to the sell point.
- **Size follows effort**: hard-to-reach pillars keep full size; easy ones are thinner or shorter, or hidden in forest.
- No pads round them; trees are thinned only in the footprint + 3 m.
- If a pillar on open ground can be driven straight up to, add an obstacle (steps across the slope, dense forest).
- An island pillar in a lake needs ground of its own: raise an islet and keep it clear of the lake's job lane.

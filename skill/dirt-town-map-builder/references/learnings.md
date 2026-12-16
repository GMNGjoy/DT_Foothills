# Case-study log: the first full build (Foothills, 1024 x 1024 m, Dec 2026, versions v1 to v136)

This is the history the topic files (cliffs, water, materials, trees-and-foliage, sell-point, missions, quartz-pillars,
editor-testing) were distilled from. Read the topic file first; come here for the why and the numbers. Coordinates and
place names below are that map's. "The owner" is the person the map was built for: their look rules are the quality bar the
skill now uses by default, but on a new map the person's own answers win.

## Project goals (keep these in view)

1. A playable map that can be shared on the Steam Workshop.
2. The process archived in Git (each site version, the generators, the previews), as proof of what was done
   and so any step can be rolled back.
3. This skill, so someone with little knowledge can build a new map from a short (even spoken) prompt.

## Verified in game

- Sites must be created with the game's "New site" form. An externally created folder never appears in the list.
- The heightmap row works with a 16-bit PNG, 1 px = 1 m, `low` and `high` in metres. The map size comes from
  `site_rect`. Without it the site stayed 512 x 512 and the heightmap looked squashed.
- **The in-game surface is about heightmap + 30 m** (`[field] height = 30`). We measured this at six spots with the
  COLUMN panel: offset 29.9 to 31.7 m, with the extra up to ~1.7 m from forest-floor hummocks.
  Swamp basins sit ~1.2 m lower.
- **water_level heights are absolute**, so they need the +30. Four versions showed no water because the
  levels were set to heightmap heights and sat 30 m underground. With +30 the bog, ponds and river filled.
- **Soil layers are bottom to top.** `["topsoil", "dirt", "clay"]` put clay on the surface and topsoil
  17 m down.
- `[site] materials`: 16 at most, and every material used must be listed. Both are fatal at load. The log
  names the material.
- Red ore paints placed along face lines appeared exactly where planned, and so did blue ore.
- Grass needs long vegetation strokes over every meadow. Small blobs left bare brown ground between them,
  which the person read as "no meadow, bare rock".
- Tree rules the person approved: oak and birch in the lowlands, only pine on steep or high ground, all three
  in random clumps, medium coverage (~33%).
- Global `site_set rocks` counts are per hectare. count = 150 littered the map with ~15,700 rocks. Rocks
  should be in clustered fields (downhill from cliffs, sometimes across an open route), not spread evenly.
- Roads and a load-out load fine. The game plants poles along every road automatically (82 poles over our
  roads). Decide whether gravel tracks should have them.
- The editor re-saves the TOML when the person presses Save. It rewrites heightmap rows as `at = [...]`,
  and adds `view_set` and `site_set open_edge`. Diff before overwriting, and carry those rows over.

- RENAME on the job ticket card changes only the `name` line in the TOML. The folder and file keep the old
  name, which is harmless. DELETE removes the site folder **and its play saves** (it shows the save count first),
  so back up `saves\\player-<name>.save` too.

## Still unverified (test before relying on them)

- Whether a second `[loadout]` or feeder is possible. The Valley save and Hilly Hauls II each have exactly one.
- Whether `water_pour` amounts are per point and cumulative.
- Whether `view_set` set by us frames the editor camera at load (very likely: the editor writes it).
- What the cover row's thicknesses do exactly (top layer depth, it seems).

## Mistakes that cost the most (do not repeat)

- **Acting on an ambiguous instruction.** "The second one (on the right)" was read as the wrong mesa. That
  turned an untouched landmark into a 129 m tower and needed a rollback. When a reference could mean two
  things, ask with named options, and restate the change before building.
- **Changing two big things in one version.** Build one system per version (water, then pads, then a
  landform), so a bad result has one cause and one rollback.
- **Mixed plan overlays.** A draft that mixed existing features and proposals on one map looked "all kinds of
  messed up". Use two panels, and label every proposal NEW.
- **Landforms that don't belong.** A concentric "wedding cake" mesa of 35 m rings on flat ground was an
  eyesore. New landforms should grow out of existing hills, with irregular outlines, steps that match the map's
  terrace scale, forest on the lower slopes, talus at the foot, and drainage.
- **No challenge.** The first playable version looked good but needed no work: blue ore could be driven up to.
  See design-guide.md.
- **Being vague about machines.** The person works across a Windows gaming PC and a Mac. Always name the
  machine and the full folder you write to, and which browser and machine a tab opens on.
- **Asking the person to do editor steps.** The editor is visual. Do the work through files, the log and
  computer use. Ask the person only for things only they can do (approvals, a screenshot when you have no
  screen access).

## Debugging checklist

1. Crash on load: read the last lines of `dirttown.log` (`dirttown.prev.log` holds the run before). Look for
   `fatal:`.
2. Something missing in game: check that the row count in the log matches your file. Check that images say
   "is 1024x1024". Hover the spot and read the COLUMN panel.
3. Water missing: compare the `water_level` height with the COLUMN surface at that spot (it must be higher).
4. Wrong place: check the coordinate mapping (image column = x, row = z - Z0) against a known feature.

## The owner's standing look rules (check every build against these BEFORE reporting)

Recorded 2026-12-11 after the same points had to be repeated across issues #8, #3 and #10. These are not
preferences to re-ask; they are the pass marks.

1. **Dark ground only where it belongs.** To the owner, topsoil and duff are the same dark ground. It may exist ONLY
   under water, along a dried-up river or creek bed, or under forest / trees. Everywhere else the ground is clay
   with grass growing straight on it: no topsoil layer, not even a thin one. At most 10% dark ground on open
   hills. Never ask about this again. If grass will not take on bare clay, report that with readings; do not put
   topsoil back.
2. **No round, same-size brushes.** Paint and plant with the editor's irregular brushes, a different shape, size,
   angle and strength per stroke, in layers (a solid base, ragged passes over it; a grass base, clumps of other
   kinds). Rows take `brush = "name", yaw_deg = N, jitter = 0..1`.
3. **Blended, not chiseled.** No uniform cross-sections, no square pads, no hard cut edges. Banks ease into the
   land; widths and depths change along a channel.
4. **Hay as sparingly as possible. Grass reaches the cliff lips and the wall feet**, with brushes under 1 m along
   the edges. A little grass on a face is fine.
5. **Cliffs are made with the cliff tool** (`profile`, kind `cliff`). When the owner says "erosion" they mean the row's
   relief. He liked relief of about 0.7 to 1.1 m every 3.5 to 5 m on walls 2 to 3 m high.
6. **Streams:** smooth curves, dark mud fading to grass, no sand. Sand only as a beach band at a lake's top water
   level.
7. **Terrace treads slope down to their lip**, never up. No ridge or trench at the wall foot.
8. **Forests, rock fields, cliffs and granite cliffs are the map's four obstacles** (owner, 2026-12-11). The way to
   the sell point and to every ore body is meant to take work. Never thin or remove one of them to tidy something
   else. Forest density matters: an obstacle forest is dense (tree brush strength about 0.75 to 0.95). When they mark
   an area for forest they mean the whole area, not a few patches in it.
9. **Prefer forest rows to single trees** (performance). Use `tree` rows only where a forest row cannot be used:
   right on a stream bank or a narrow step.
10. **Sizes follow effort.** Pillars that are easy to reach are thinner or shorter; hard ones keep their size
    (issue #13). An easy one can also be hidden in a forest.
11. **Sand** appears only as a beach band at a lake's top water level. Streams, pools and their banks get none.
12. **Small steps from an approved version.** After a look is approved, change only what was asked. Do not re-ask
    a question they have answered; save the answer as a rule the same day.

## What the game does that the files do not show (learned the hard way, 2026-12-10/11)

- **Surface height = heightmap + 30 + the cover layer.** The `cover` row lays its layer on top of the heightmap
  (sand 0.5, topsoil 0.3 / 0.4, duff 0.4, gravel 0.5, rock 1.0 by the image's value). Any height you hand to a
  cliff row, a water level or a sill must include it. Paint rows replace material and do not add height.
- **The `forest_floor` row raises the ground under every tree-brush stand** (up to `rise_height`, 1.7 m here) and
  lays thick topsoil with a duff film; later grass rows do not take there. A channel, floor or open hill that must
  hold a height or stay green needs its trees cleared with `tree_thin` in a row placed BEFORE the forest floor
  row. Single trees planted afterwards with `{ tool = "tree", x, z, species, scale }` bring no duff.
  **But a group of them seems to** (v86 test, 2026-12-13): after 10 single trees went in 7 to 16 m round a drain
  pit, the game showed 0.56 m of duff there and the surface about 1.5 m above the built height. Where a height
  matters, keep single trees few, 14 m from the spot and 13 m apart. Tested in v86f: no duff, and the surface within 0.15 m of the built height.
- **Use the cover layer's real thickness per cell, never one number for the whole map.** Sand is 0.5 m, dirt 0.3 / 0.4. Counting 0.4 m everywhere put
  the Bog Lake job 0.1 m too high (v102 to v105). With the `cover` image's values five of six column readings agreed within 0.04 m.
- **An island job needs a lane of deep water, not just the right level.** It shows at most 99 % until a closed ring of water at least `depth` deep runs
  round the spot inside `radius`. A lane 0.75 m wide did not count (v106), one of 1.25 m did. Build for 3 m or more at the finishing level.
- **The F8 dump's `state.txt` has every job's exact state:** `task 5 island Bog Lake done 0 progress 0.9900`.
- **A proof map for a lake job needs everything the player has to build.** The bog leaks through its outflow until it is banked up, so a lake laid in at
  33.8 m fell within two minutes and the job stopped at 95 %. Lay the water over the whole connected lake, or it spreads and sinks.
- **A cliff row's wall stands at the old top edge.** The rest of the old slope becomes its flat floor. Paint the
  face material only on that narrow wall band, every 0.7 m along it, and paint it last.
- **A cliff row's floor height is its path height.** Set each path point to the surface height at the floor's
  outer edge (plus about 0.05 m), or the floor ends in a ridge or a trench.
- **Slope limits on plant rows leave steep ground bare.** Use them only where a face must stay clear.
- **A dam alone blocks nothing** when the basin below is the lowest ground: water goes round. A blockage needs
  somewhere else for the water to go: a way off the map (see the map edge note below) or a drain spring
  (`{ tool = "spring", x, z, radius, height = -1000 }`) in a side pit behind a lip.
- **Spring `rate` is m3 per second.** Placed water that stands above its outlet surges at load.
- **Row filter keys:** `slope_min_deg`, `slope_max_deg`, `height_min`, `height_max` (game heights) work on paint and
  plant rows.
- **Measure in the game, not in the files.** A check that compares two numbers from the files proves nothing about
  the surface. Ask for column readings along a line, and state predictions before the load.


## Lessons from the ore pit, the pools and the stream (issues #13 and #14, v66 to v75, 2026-12-11/12)

Each line was read back from the game unless it says otherwise.

**Height**
- **The height file's range can be lowered.** The `heightmap` row's `low` may be negative. Re-encode the PNG over
  the new range and the rest of the map moves by under a millimetre. Lowest surface = `low` + 30 (+ cover). A trial
  build with a small test shaft proved it before the real build (v70 trial: low -16.0, shaft read 18.4 m).
- The game's own text: the height file is added to the bedrock, and the soil layers ride on top.

**Paint**
- **A soft paint stamp only replaces the ground fully out to about half its radius.** For a full change of ground,
  put soft stamps on a grid no wider than 0.4 of the radius from any spot (2 m grid for radius 3.8 to 4.2), and
  check that coverage in the generator. Stamps with irregular brushes are decoration; never count them as coverage.
- **Paint takes the plants off the ground it touches.** Replant over everything the stamps reach (the stamp centres
  grown by the full radius), dense first (soft, hardness 1, 2 m grid), then ragged passes. Otherwise a bare band
  with a sharp edge shows where the paint ended.
- **A tree brush circle is not a map of forest ground.** The forest floor only appears near trees that actually
  grew. To put clay under a rim forest's gaps, paint the whole strip before the forest floor row; the game lays its
  forest floor back where trees really stand.
- A sump or drain pit on open ground shows as a dark hole. Do not call it hidden.

**Cliff rows**
- **An ore wall:** name the ore as the cliff row's `rock_material` (with `rock_shelf` 5, `rock_cover` 0.6). The game
  lays the wall as a body of that ore: readings behind the lip gave red ore 8 m and blue ore 14.8 m thick.
- **The ore body is bare on the face right up to the lip.** To keep an ore hidden under a water line, paint a clay
  cap on the face above that height (`height_min`, `slope_min_deg`) and paint the ore only below it (`height_max`).
- **`slope_min_deg` on a wall's paint** keeps the material on the face and off the level ground beside it.
- **Never leave a gap in the middle of one cliff row.** The row's line runs straight across the gap and the tool
  cuts along it. Where a wall must be left alone (a notch, an outflow, a fall), end the row and start a new one, and
  have the generator fail if any row's line crosses the spot. A row that crossed the overflow notch cut it 4 to 6 m
  too deep and the lake ran out.
- **Cliff rows on a step already cut in the height file work.** Put the path 0.8 m inside the higher ground (3 m
  inside when the relief is about 3 m) and the floor on the low side.
- **Relief cuts back from the height file's edge.** A wall with 3 m relief makes recesses 3 to 6 m behind the
  drawn edge. Anything laid from the height file's outline (water, plants) must reach past it.

**Water**
- **Nothing flows in the editor until Run is ticked** (bottom bar). After a load the water stands where it was
  placed. Every water check: read once, tick Run, wait at least three minutes, read again. A "dry stream" in an
  editor pass without Run means nothing.
- **A `water_level` disc only wets the cells inside its radius.** Lay the start water over everything later rows
  can cut (the basin plus about 10 m) on a tight grid (6 m, radius 9), or the lake pours into dry recesses when Run
  starts and drops (1.5 m here) and dry faces show below the water line. Check the coverage in the generator.
- **Place a pool a little ABOVE its outlet sill** (0.25 m), so it spills from the first moment and the beds below
  start wet.
- **A bed that is only cut fails where it crosses a slope:** there is no bank on the downhill side and the water
  leaves. Run cascades down the fall line, give a crossing bed a low bank (0.5 to 0.7 m), and run a long stream
  along the ground's own low line, found by tracing water on the untouched ground first.
- **Trace the water in the generator before reporting:** fill every hollow to its spill point (priority flood from
  the map edges), follow the way out from the spring, and require the order you designed (pool, pool, ..., lake,
  outlet, map edge).
- Flow numbers that read well here: creek 2.5 m3/s, river 5, a hillside stream 1.5 (0.2 to 0.3 m deep in a 3.2 m
  bed). 0.3 m3/s did not register as water. A lake of 5,100 m2 rises 1.8 cm a minute on 1.5 m3/s: say so before
  someone waits for it.
- **The map edge does not let water out by itself, even with `open_edge = "on"`** (lab maps and v98, 2026-12-13). A level
  opening, a crater and a sheer drop at the edge all held the water like a wall. What worked: drain springs on the outer
  lip (`x = 1`, `radius = 1.5`, `height = -1000`, every 3 m), or ground that slopes evenly down to the edge.
- **Keep such drains small.** Radius 4 to 6 m reached the pit through the ragged inside of its wall and emptied it with
  the wall closed (v100). The wall in the game is lower in places than the height file says.
- v99's 16 drains came with about 6 s more loading time (30 to 32 s, then 36 to 39 s). 6 drains loaded no faster.
- Prove a drain with the F8 dump from Play: `metrics.json` has the map's total `water` once a second.
- A finished job pays into the player's own profile (`player/owned.toml`), on every map. Give test maps `pay = 0`.

**Trees near water**
- **Forest rows raise the ground under them** (the forest floor). Keep them 13 to 20 m back from every bed and
  pool, thin trees within about 8.5 m of the bed in a row placed before the forest floor, and use single `tree`
  rows right at the banks (they bring no forest floor).

**Boulders**
- **Many rocks: use the rock field image. Few big ones: use the rock brush.** 1,431 `rock_brush` rows held the game up
  for 46 s at every load (v87: 75.7 s against 30.7 s for v86). With 356 brush rows and the rest in `rock_fields.png`
  the load was 31.7 s (v88). The `rocks` row's `count` is rocks per hectare at image value 255, so the image adds up to
  sum(value) / 255 * count / 10,000 rocks: 1,651 predicted, 1,595 thrown. With the old `count = 3` nothing showed.
- Load times and rock counts are in the game log: `site '...' loaded in N ms`, `[rocks] throws N rocks`.
- Big half-buried boulders at a water's edge: `half_min` 1.1 to 1.5, `half_max` 1.9 to 2.6, `sink = [0.5, 0.9]`.
  Keep them out of a pool's outlet.

**Missions**
- A workshop map on the build PC, `...\Dirt Town\<id>\workshop\3851263065\hillyhauls2.toml`, holds working
  `mission_set` and `task_add` rows (sold, blown, rescue, drain, fill, pile, cover, level, clear, crush, rock). Copy
  the row forms from it. Not yet loaded on our own map.

- **Job ids must count up in row order across the whole site** (`task:0`, `task:1`, ...). The game skips a job with any other
  id, then every job after it, and then the missions left without jobs (v101, 2026-12-13). Renumber after moving rows.
  `check_site.py` checks this now; the game log says "the next is task:5, not 'task:6'; skipped".

**The editor and the game**
- The Map tab's picture is captured from the pause screen of the editor's PLAY test drive (done on v75 by the
  screenshot pass, 2026-12-12).
- **The crash on leaving is the game's, not the map's.** The build PC's log shows exception 0xc0000005 inside
  `dirttown.exe`, "while decompressing": 14 times between Dec 4 and Dec 12, 2026, on three game builds, including
  tiny early maps, and three times on Dec 11 (v73, v75 and the v75 test drive). The crash data points at neither
  the map nor the processor, whatever the Windows dialog says. Nothing is saved when it happens. Note it and carry on.
- Load time grows with the row count: about 40 s at 13,000 rows.

**Roads and pads (v108 to v110, seen in the editor)**
- A player road off a pad is the road tool's dirt road (v20 settings: `layers = "dirt"`, `grade = true`, width 5, margin 5, wear 0.8), not painted ruts.
- **A graded dirt road digs a ditch all round itself, both ends included.** Started at a pad's edge, the ditch cuts it off from the pad. Start it
  about 9 m inside the pad and put the ground round both ends back with `flatten` rows after the road, then the pad's paint, then grass.
- `flatten` heights are absolute surface heights, the ones the editor's column card shows (no separate +30 sum needed). Its third point value is the weight.
- Set sloping ground with `flatten` in 0.02 m steps, then a `smooth` pass. Steps of 0.1 m show as ripples. Replant everything the strokes touched.
- Clearing plants farther out than the pad's paint reaches leaves a ring of bare reddish dirt. End the paint where the clearing ends, then plant ragged grass over the edge.
- A strip of another cover class under a machine can show as a raised shape: class 6 is 1.0 m thick, the others 0.3 to 0.5.
- `tree_thin` for a pad goes before the `forest_floor` row, or the rise it makes under trees stays as a rim.
- No power poles appeared along either dirt road.

**Ways through a forest (v111 to v115, seen in the editor)**
- **The forest floor reaches several meters past the trees** (topsoil up to about 12 m out on an open hillside, ground 0.5 to 1.1 m higher).
  A way beside a forest needs, after the `forest_floor` row: `flatten` to the planned height, `smooth`, `paint` dirt (thickness 2 m, which takes the
  topsoil out), then grass. The way read within about 0.3 m of plan (v115).
- `flatten` strokes of radius 1.5 on every meter, low to high, land 0 to 0.3 m high on slopes of 30 to 60 %.
- Stop the height work where the trees begin. Going on under them strips the undergrowth and shows red dirt (v114).
- **Soft grass strokes run out before their full radius.** Plant about 3 m past everything that `flatten`, `smooth` and `paint` touched, or a bare
  red rim stays round it (v114). Counting grass at 60 % of its radius was a check that held in the game.
- Trees stood near the east edge of the map where no row of ours plants any. `tree_thin` before and after the forest floor cleared the way there.
- The straight line of a forest block goes away with a few single trees of mixed kinds in front of it.
- Zoom in on the COLUMN panel before trusting a reading: a likely misread was chased through three builds.

**Working method**
- **Ask where, on a card, before building, when a place is described and not marked.** When it is marked on an
  image, measure it from landmarks in that image and say how sure the measurement is; do not ask again.
- **A change the game cannot be asked about gets a trial build:** one change, one or two readings that prove it.
- **State predictions before each load,** and name what is new and unseen in the build.
- **When a reading contradicts the plan, find the cause in the file before changing anything,** and say whether the
  cause is confirmed or only likely.
- The owner's verdict is on what the screen shows. A file check passing is not a result.

## A standing lake in an existing hollow (v119 to v122, issue 24, confirmed by the owner 2026-12-14)

- **Check the hollow first** with a priority flood from the map edges: closed or not, spill level, and at which level the water reaches the next
  hollow. Choose the level below that. Here: lowest point 40.8 m, spill 52.2 m, level 47.0 m. It held 47.00 m through two Runs without a spring.
- **Beach strokes:** radius about 4.3 m at irregular places along the water line. Radius 2.2 m on a 2 m grid left a dot pattern and a stepped edge.
- **A `height_max` on a paint row fades out below its value:** sand limited to 0.5 m above the water ended at about 0.2 m. Let the sand run on
  under the grass (limit 0.8 m) and plant grass back over it, or a bare red strip of dirt stays between them.
- **Grass strokes need overlap:** single soft strokes of 1.1 m did not show beyond about 0.6 m. Use radius 2 m every 0.9 m.
- `paint` replaced the top layer here, it did not raise the ground.

## Cutting the hay and the round foliage (v126 to v129, issue 28, signed off by the owner 2026-12-15)

- **Keep round grass rows as the base.** Round grass on grass cannot read as round. Only the other kinds (lawn, scrub, heath,
  flowers, hay) show circles. v126 swapped the solid round lip grass for patchy irregular pieces and left bare grey rock strips
  1 to 4 m wide along every granite lip. Swapping a round grass FILL (the sell point road's ends) left a 15 to 20 m red patch.
- **A granite face's rock paint reaches onto the tread.** 0.3 m of dirt painted with `slope_max_deg = 30` right before the lip
  planting turns the flat strip back to soil, keeps the face granite, and grass takes on it (v127).
- **The lower face angle smooths a jagged lip; lower relief does not** (v128, one change per wall in one load): face 82 to 76
  (or 85 to 80) gave smooth top edges with or without a relief change; relief 1.5 to 0.6 alone left the sawtooth. A lower
  angle moves the top edge back by height x (cot new - cot old), 0.4 to 1.4 m here, so lay the lip rows again there.
- **Open-field scatter has to be denser than it looks on a plan.** 300 clumps over 131,000 m2 read as "almost nothing" at eye
  level. The owner's "light but visible" came at about 1,200 clumps (scrub, hay, flowers in separate passes, 1 to 5 irregular strokes
  of 0.5 to 2.5 m each, in drifts from a slow noise, at strength 1). Hay stays the sparsest.
- **Grass passes do not hide some red flecks.** Two extra passes left the flecks on the terraced mesa's lowest lip and the
  crusher road's east edge as they were, and the notches at (496,-16) stayed after every nearby v127 to v129 paint row was
  removed. Those are ground work (issues 26 and 27), not foliage.

## Dirt steps across an open hill (v130 and v131, issue 29, signed off by the owner 2026-12-15)

- **Lay steps on contours of a broadly smoothed hill** (gaussian sigma about 9 m). Raw contours hook round small noses and give walls of
  0 to 11 m along one row; where even the smoothed contour hooks, draw the path by hand.
- **Space the steps by wall height plus tread rise:** each step's top contour = the one below + its own wall + about 4 m. Then no floor
  runs into the next step's lip. Search the floor width for the wanted median wall height instead of wall / tan(slope).
- **A single cliff row ends in a blunt full-height cut.** The margin does not taper the wall. Taper it with one full-width middle row and
  8 short end rows (2.5 m each) whose width falls from 15/16 to 1/16, each floor at the ground height of its own outer edge (v131).
  Raising the floor at the ends instead would build a shelf, because a floor above the ground fills.
- Relief 0.8 m every 5 m gave deep vertical gullies on 6 to 8 m dirt walls; 0.5 m every 6 m did not.

## Part cover on a dark patch (v132 to v134, issue 26, signed off by the owner 2026-12-15)

- The owner keeps the dark ground on the big patch east of spawn and wants it partly covered: heath (the forest floor row's own floor
  plant), scrub and flowers. About 40 % soil showing was accepted.
- **Irregular brushes at hardness 0.5-0.8 plant sparsely.** A 7 m clump grid at 60 % left about half the soil bare. Along a forest edge
  this read as a line. What worked: rough_fbm heath strokes at hardness 0.85-1 on a 3 m grid, kept with a chance falling from 95 % at
  the tree circles to 25 % at 18 m out, so the forest heath fades into the patch.
- **"Raised square dirt slabs" were 1-4 m specks of cover class 5 (gravel, 0.5 m) in the cover image**, among duff (0.4 m). No row
  caused them. Fix them in the cover image (class 5 to 4), not with rows.

## Removing test maps for good (2026-12-15)

- Site folders deleted while the game is closed come back: at the next start Steam Cloud sees them missing and downloads them again.
- Delete them while the game is running (start it with `steam://rungameid/5275590`, wait about 20 s), then close the game. At exit
  Steam's `logs\cloud_log.txt` shows "Delete OK" for each file, and they stay gone at the next start. Saves are keyed by the folder
  name (`saves\player-<folder>.save`); the test maps had none.

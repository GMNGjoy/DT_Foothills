# Missions (jobs): how they work and how to write them

A site's jobs are recipe rows: `task_add` (one per task), `mission_set` (a mission's title and texts) and
`ride_key_add` (the opening camera flyover). The editor's Missions tool writes the same rows. All forms below loaded and
ran on a 1 km map (19 tasks in 4 missions, Dec 2026) unless marked.

## Rules that decide whether a job loads

1. **Task ids count up in row order across the whole site**: `task:0`, `task:1`, ... with no gap or repeat. The game
   skips a task with any other id, **then every task after it, then the missions left without tasks**. The log says
   "the next is task:5, not 'task:6'; skipped".
2. **Mission numbers:** a task with no `mission =` key belongs to mission 0. Others carry `mission = 1`, `2`, ...
3. **A `mission_set` row must come after its mission's first task.** Simplest: all `task_add` rows, then all
   `mission_set` rows, then all `ride_key_add` rows, at the end of the recipe.
4. Use `name =` on tasks (not `title =`), or the job shows "untitled job". Missions use `title`.
5. After every build: `check_site.py` (ids and order) and, after the load, search `dirttown.log` for "skipped".
6. Sites are cached: test a job change from a NEW game after restarting the game.

**Reordering effects.** Inserting or moving a task (e.g. making "clear the trees" the first task of a mission)
renumbers every later task: rewrite all later ids in the generator and re-check. Tasks show in their row order inside
their mission; missions show by number. Moving a row between missions changes only its `mission =`, but its id still
follows row order.

## Mission rows

```toml
{ tool = "mission_set", kind = "mission", title = "Water Management", brief = "Mire Lake should be a lake, but its water is blocked. ...", done = "The water runs where it should, lakes are filled up.", group = "Map/missions" },
{ tool = "mission_set", mission = 1, kind = "mission", title = "Restore the Azurite Pit", brief = "Drain the water to regain access to the pit.", done = "...", tracked = false, group = "Map/missions" },
```

- `brief` is shown when the mission starts, `done` when it is finished. Mission 0 is tracked on screen;
  give the others `tracked = false`.
- Write player text in the person's words, and get their OK on every text before building. Keep it short and concrete
  ("Dam up the outflow", not "Bank up").

## Task rows (by kind)

Common fields: `id`, `mission`, `kind`, `name`, `sheet` (the job-sheet line; `{}` is replaced by progress),
`bill` (the paid line), `pay` (dollars), and a place: a rectangle `x, z, sx, sz, yaw_deg` or a disc `x, z, radius`.

| kind | Example (abridged) | Done when |
|---|---|---|
| `sold` | `kind = "sold", name = "ironstone from the North East Mesa", x = 830, z = -490, material = "rusty_ore", tonnes = 500` | that many tonnes of the material sold. It knows the material, NOT the place: with two deposits of one ore, a tonne from either counts on both rows. |
| `blown` | `kind = "blown", name = "Mire pillar", x = 231, z = -374, sx = 17.3, sz = 17.3, yaw_deg = 0, material = "quartz", height = 34.9, share = 0.9, pay = 2500` | `share` of that material above `height` in the rectangle is gone. Pillars: height = the pillar's base, share 0.9. Also works for DIGGING: a dirt plug in a channel (`material = "dirt"`, `height` = planned bed level, share 0.13 to 0.24 sized so a ~5 m cut does it). |
| `island` | `kind = "island", name = "Mire Lake", x = 222, z = -369, radius = 23, depth = 0.5, pay = 25000` | a closed ring of water at least `depth` deep runs round the spot inside `radius`. The only kind that answers to rising water: use it for "fill the lake". Shows at most 99 % until the ring closes; build a lane 3 m+ wide at the target level. Pick depth/level from the lake's volume (80 % full = level X). |
| `drain` | `kind = "drain", name = "Sunken Pit", x = 95, z = 23.8, sx = 30, sz = 3, yaw_deg = 0, depth = 0.1, share = 0.85, pay = 15000` | `share` of the rectangle's once-wet area is drier than `depth`. A small rectangle on the floor answers the same as the whole pit and loads far faster (whole pit: +34 s). Optional `stencil`. |
| `clear` | `kind = "clear", name = "pit entrance", x = 132, z = -33, sx = 40, sz = 66, yaw_deg = 0, pay = 10000` | no tree AND no felled log left in the rectangle (logs must be hauled out). Sheet counts "N trees left". Options: `stones = true` + `half_min`, `material` + `also`, `tolerance`, `share`, `protected_trees = [[x, z], ...]` + `fine`, `stencil`. |
| `level` | `kind = "level", x = 369, z = -609, sx = 6, sz = 18, yaw_deg = 15, height = 40.0, tolerance = 0.5, share = 0.8` | loaded in a test site (editor shows pad "any ground", mode "crown"); not used on a finished map. |
| `rescue` | `kind = "rescue", machine = "excavator", x, z, sx, sz, yaw_deg, pay` | seen in a workshop map (pull a machine out of a bog). |
| `fill`, `pile`, `cover` | `kind = "fill", ..., material = "sand", tonnes = 60` ; `kind = "pile", ..., material = "sand", height = 2, to = 20, step = 1` | seen in a workshop map; `fill` loaded in a test site. |

Other kinds the game knows (no tested form): reach, jump, find, rock, stones, strip, crush, blast, track, laps, drop,
todo, gap, scrub. Get a form for any of them by adding one with the editor's Missions tool on a scratch site, saving,
and reading the row. There is no "water level" kind: use `island`, and `drain` for the opposite.

Units and places: `height` values are absolute game heights (like `water_level`). A finished job pays into the player's
own profile on every map, so give test maps `pay = 0`.

## Designing jobs

- One mission per goal (water, a pit, ore delivery, pillars). Order tasks the way the player will do them.
- Each blocked thing the player must fix is a task with a place: a plug (`blown` on dirt), a wall to blast (`blown` on
  rock, or a `drain` that only completes once it is open), a forest to clear (`clear`).
- Ore delivery: one `sold` row per ore and target. If two places hold the same ore, say so in the text; the counts are
  shared.
- Prove water jobs with a proof map that includes everything the player has to build (e.g. the dammed outflow), or the
  water leaks and the job stalls at 95 %. Read progress from PLAY: F8 writes `state.txt`
  (`task 5 island Bog Lake done 0 progress 0.9900`).

## The opening flyover

```toml
{ tool = "ride_key_add", id = "key:0", ride_tick = 240, pos = [992, 114.5, -128], look = [940, 79.1, -195], fov = 55,
  text = "This land is full of ore, and its water is stuck. We're here to move both.", group = "Map/missions/flyover" },
{ tool = "ride_key_add", id = "key:1", ride_tick = 789, pos = [548, 90.4, -128], look = [532, 66.5, -58], fov = 55, group = "..." },
```

- Keys `key:0`, `key:1`, ... in order; `ride_tick` rises (~480 to 680 ticks between stops worked); `pos` and `look` are
  [x, y, z] with y as an absolute height (put the camera 30 to 60 m above the ground it looks at); `text` optional.
- One stop per mission feature (sell point, each ore, each blocked water, pillars), ending back at the start.
- Check every stop in the editor: a stop's view can be blocked by a hill or a tree.

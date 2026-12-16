# The sell point (load-out), spawn and pads

## How selling works

The player hauls material to the sell point and tips it into the **feeder's hopper**. The feeder's conveyor loads the
load-out's trucks, which drive it away; the game counts it as sold. `sold` tasks count tonnes sold by material
(missions.md). The feeder and its trucks are locked: the player cannot drive them.

## Rows (verified, signed off on a 1 km map)

```toml
# trucks' road: paved, enters from a few metres OFF the map edge
{ tool = "road", id = "edit:0", layers = "paved", grade = false, width = 6, margin = 6, smooth = 20, firm = false,
  points = [[-12.0, -793.0], [8.0, -793.0]], group = "Map/sell point/trucks road" },
{ tool = "node_extend", id = "edit:0", at = [8.0, -793.0], to = [24.0, -793.0], group = "..." },   # one per extra point
# the load-out
{ tool = "machine", name = "feeder", x = 46.22, z = -798.64, yaw_deg = 310, locked = "The load-out runs itself", group = "..." },
{ tool = "machine", name = "hooklift", x = 14.0, z = -793.0, yaw_deg = 90, locked = "The load-out's truck", group = "..." },
{ tool = "machine", name = "hooklift", x = 3.0, z = -793.0, yaw_deg = 90, locked = "The load-out's truck", group = "..." },
{ tool = "spawn", machine = "hooklift", x = 14.0, z = -793.0, yaw_deg = 90, carried = "tipper", group = "..." },
{ tool = "spawn", machine = "hooklift_2", x = 3.0, z = -793.0, yaw_deg = 90, carried = "tipper", group = "..." },
```

```toml
[loadout]
feeder = "feeder"
trucks = ["hooklift", "hooklift_2"]
```

- **One load-out per site** (one `[loadout]`, one feeder). A second sell point can have a road and pad, but no second
  feeder is known to work. `check_site.py` warns on two feeders and errors on a feeder without `[loadout]`.
- Road ids (`edit:N`) are unique per road; `node_extend` adds points; `road_wear_set` (`wear = 0.7` to 0.8) gives a worn look.
- The game plants power poles along paved roads automatically (~every 10 m). None appeared on graded dirt roads.

## Layout that worked

- **Trucks' road:** either a teardrop loop 26 to 30 m across (Valley style) or, where space is short, a **U**: in from off
  the map edge on one leg, a half circle under the conveyor head, and out off the edge on the other leg (lanes ~3 m
  apart). Level the road area with a ~16 m falloff in the heightmap.
- **Feeder** on a packed patch (roadmix paint, 0.4 m) beside the road, conveyor head over the road. Point its chain into
  open ground, not into forest.
- **Dump pad** at the hopper: a raised flat top ~20 x 15 m (big enough to turn a truck), ~1.3 m high, with a short steep
  rock face (~1 m) on the hopper side so the hopper's lip is at pad height, 3.5 m grass slopes on the other sides and a
  ~10 m ramp at the far end. Soft irregular outline, grass fringe, granite (`rock` paint 1.8 m) on top. Build the shape
  in the heightmap; no hard square `block` pads.
- **Track off the pad:** a short graded dirt road toward the map, ending in a dead end for players to link their haul
  road to (`layers = "dirt"`, `grade = true`, width 5, margin 5, wear 0.8). Painted two-track ruts (roadmix in two lines,
  grass between) also work. Note on graded roads: they dig a ditch all round themselves, both ends included. Start the
  road ~9 m inside the pad, then put the ground back round both ends with `flatten` (0.02 m steps) and `smooth`, then the
  pad's paint, then grass.
- **Make reaching it a challenge.** The sell point is the goal of every haul: put obstacles between it and the ore
  (dense forest, rock fields, cliffs, granite walls). A hill in front of it should need real road work (switchbacks), with
  the easy route being the long way round. Don't put quartz pillars or ore right beside it.

## Spawn, crusher and machines

- Spawn: a natural shelf with room to park, set in `[avatar]` (`position = [x, z]`, `yaw`). Starting machines as tables or rows:
  ```toml
  [[large_loader]]
  x = 937.0
  z = -188.0
  yaw_deg = 90
  [dozer]
  x = 953.0
  z = -188.0
  yaw_deg = 270
  ```
  ```toml
  { tool = "spawn", machine = "truck", x = 942, z = -197, yaw_deg = 90, forward_station = "hitched", own = "owned" },
  { tool = "machine", name = "excavator", x, z, yaw_deg },        # also hauler, compactor, dirtbike, truck
  { tool = "attachment", name = "wheeled_crusher", x, z, yaw_deg = 0 },   # also breaker, planing_bucket, rock_claw, pipe_small
  ```
  Player names: `truck` = pickup, `forward_station` = trailer only the truck can tow, `hauler` = articulated dump truck,
  `large_loader` = large wheel loader.
- Crusher: a pad at the foot of the easiest blastable (granite) cliff, kept in its forest if the person wants it hidden.
- Pads: soft irregular outlines, edges eased into the land, no square slabs. `tree_thin` for a pad goes before
  `forest_floor`. A strip of a thicker cover class under a machine can show as a raised shape.

# Designing a Dirt Town map people want to play

Dirt Town is about earthworks: dig, blast, haul and sell. A map is good when getting the material from
where it is to where it sells takes real road-building. A good-looking map with easy drives is boring.

## Challenge comes from the route, both ways

- Every resource needs a hard leg, either **to** it or **from it to the sell point**. "It's not just
  about getting to the ore, it's about getting from the ore to the sellpoint and back."
- Put the most valuable ore (azurite) as far as possible from every sell point, up multiple cliff bands
  (30 m or more), on the side facing away from the approach, so roads must climb and circle. A good target
  is a several-day project.
- Use obstacles between zones: terraced cliffs (5 to 20 m faces), rivers and gorges that need a bridge or fill,
  deep bogs that must be filled, drained or bypassed, rock fields that block easy corridors, and steep forest.
- Mix smooth and terraced ground. Put terraces where the ore is and along the routes players will use, not everywhere.
- Lay out distances on the plan (for example "blue to SP1 about 860 m") and keep the starter resource (red ore)
  shorter but still roadwork.

## Resources as the game presents them

- Red ore (`rusty_ore`) and azurite (`blue_ore_2`) show on the faces of terraces and cliffs. Paint them
  along the face, 2 to 3 m deep.
- Blastable stone (`rock`): cliff faces of 5 to 20 m, painted 5 m or more deep, or whole landforms made of rock.
- Quartz pillars: columns 7 to 11 m tall (raised in the heightmap and painted `quartz`) to blow with dynamite.
- Sand and gravel: loose piles that can be scooped.
- Missions (`task_add`): selling targets, pillars to blow, a machine to rescue from a bog, a marsh to drain,
  material to deliver or stockpile.

## Sell point and start

- A sell point is a load-out: a paved road from off the map edge to a teardrop loop, the feeder on a packed
  patch beside it, and trucks parked on the road. Level a 50 x 50 m area.
- Add a short brown gravel two-track from the sell point toward the map, ending in a dead end, for players to
  link their haul road to.
- Spawn and crusher: flat 40 x 40 m gravel pads in sensible spots (spawn on a natural shelf, crusher at the
  foot of the easiest blastable cliff). Place the starting machines and the avatar on the spawn pad.

## Making landforms belong

- Grow features out of the existing terrain (a hill becomes a mesa), with irregular outlines, spurs and
  gullies. No concentric rings.
- Match the map's step scale. Make cliffs taller where they matter, but transition into them.
- Dress them: pine on steep ground, boulder fields below cliffs, a creek draining off the top or side.
- Plateaus that run off the map edge make the edges feel like part of a bigger landscape.
- Show a 3D render and a top view and get approval before adding a big landform to the map.

## Look and feel that worked

- Example (Foothills): meadows of grass with hay patches, heath around bogs and shores, oak and birch lowlands,
  pine slopes, a river running downhill corner to corner, three bogs, a sandy-shored lake.
- Reference maps to study on the Workshop: Hilly Hauls II (roads, load-out, swamps, missions), Quartz Quarry
  ("rebuild the washed-out road"), Megaproject: Ejecta (team project, quartz gravel field).


## Worked example: an ore location that takes work (a flooded pit on one map)

What the person asked for, in their order, and what it took:
- A pit that steps down toward the map edge: top level, a red ore bench 10 m lower, a blue ore floor 15 m below
  that. Walls of 3 to 4 m read as too easy.
- The deepest ore under water, held by a granite wall on the map edge that must be blasted to drain it, with an
  overflow notch so the pit never overfills.
- Ore in the walls, not only on the floors, with stretches of clay and granite between.
- Benches that look disused: uneven ground, piles of dirt, gravel and rubble in the way.
- Forest over the whole top level and tree stands on the bench, so getting in and down is hard; the easy way in
  blocked with trees.
- A reason for the water: stepped pools of different sizes up on the mountainside, a spring in the top one,
  cascades that wander, a stream along the natural low line into the pit, boulders at the water's edge, trees and
  scrub along the banks.
- Dense forest along a bare map edge hides the edge.


## The default quality bar (from the first map's reviews; check every build before reporting)

Use these unless the person says otherwise. They were pass marks, repeated until they were met.

1. Dark ground (duff, topsoil) only under water, in dry beds and under forest. Grass straight on dirt elsewhere. Remove it
   at the source, never cover it.
2. No round, same-size brushes, except the grass base. Irregular brushes, varied sizes and angles, layered passes.
3. Blended, not chiseled: no square pads, no uniform channel cross-sections, banks eased into the land.
4. Hay as sparingly as possible. Grass reaches cliff lips and wall feet (0.5 to 1 m brushes).
5. Cliffs only with the cliff tool. "Erosion" means the row's relief.
6. Streams: smooth curves, dark mud fading to grass, no sand. Sand only as a lake's beach band.
7. Terrace treads slope down to their lip.
8. Forests, rock fields, cliffs and granite walls are the obstacles. Never thin one to tidy something else; an obstacle
   forest is dense. When the person marks an area for forest they mean all of it.
9. Forest brush strokes, not single trees (performance).
10. Sizes follow effort: easy-to-reach pillars are smaller.
11. Small steps from an approved version: change only what was asked.

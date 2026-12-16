# Foothills

A custom site (map) for **Dirt Town** (Skyturns, Steam app 5275590).

**[Get it on the Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3856906919)**

![Pit mine and stepped pools](screenshots/01_pit_mine_and_stepped_pools.jpg)

Foothills is a rugged stretch of forested hills where nothing comes easy. The land is full of ore: ironstone and azurite in stepped red and blue mesas, a flooded azurite pit, and eight quartz pillars hidden in hard-to-reach spots across the map. Dense forest, rock fields, terraced clay cliffs and blastable granite walls stand between you and the sell point, so every haul road has to be earned. The water is broken too: redirect the spring, unblock the North River, free Boulder Lake and dam up Mire Lake's outflow until it fills around Quartz Island. Clear, dig, blast and build your way through the Foothills.

## At a glance

- Size: 1024 x 1024 m
- Two azurite deposits
- One ironstone deposit
- Multiple granite cliffs
- 8 quartz pillars
- 3 ore delivery tasks
- 7 water tasks
- 1 land clearing task

## Screenshots

| | |
|---|---|
| ![Red mesa](screenshots/02_red_mesa.jpg) | ![Blue mesa](screenshots/03_blue_mesa.jpg) |
| Red mesa (ironstone) | Blue mesa (azurite) |
| ![Granite hill](screenshots/04_granite_hill.jpg) | ![Mire Lake](screenshots/05_mire_lake.jpg) |
| Granite hill | Mire Lake |
| ![Sell point](screenshots/06_sell_point.jpg) | ![Start location](screenshots/07_start_location.jpg) |
| Sell point and load-out | Start location |
| ![North lake hollow](screenshots/08_north_lake_hollow.jpg) | ![Aquifer and river](screenshots/09_aquifer_river_downhill.jpg) |
| North lake hollow | The aquifer and river, running downhill |

## Missions

| Mission | What to do |
|---|---|
| Water Management | Turn the river at the source pond into Boulder Lake, cut the lake's bank and the old channel to Mire Lake, dig out both plugs on the North River, and dam Mire Lake's outflow so it fills. |
| Restore the Azurite Pit | Blast through the granite wall on the map edge to drain the Sunken Pit. |
| Ore Delivery | Dig ironstone and azurite and tip it into the load-out hopper at the sell point. |
| Quartz Destruction | Find the eight quartz pillars and bring each one down with drill and dynamite. |

### Jobs and rewards

| Job | Reward |
|---|---|
| Boulder Lake flooded | $10,000 |
| Boulder Lake bank cut | $5,000 |
| Channel to Mire Lake dug | $5,000 |
| Upper plug dug out | $5,000 |
| Lower plug dug out | $5,000 |
| Mire Lake filled | $25,000 |
| Pit entrance cleared | $10,000 |
| Sunken Pit drained | $15,000 |
| Each quartz pillar down (8 pillars) | $2,500 each, $20,000 in all |
| Ore sold (Central Mesa azurite, North East Mesa ironstone, Sunken Pit azurite) | Paid at the sell point |
| **Total for the 16 paid jobs** | **$100,000**, plus ore sales |

## Map statistics

All figures come from the released site file (version 139).

| | |
|---|---|
| Size | 1024 x 1024 m |
| Elevation | -12.9 m to 102.9 m (about 116 m of relief) |
| Missions | 4 |
| Jobs | 19 (16 with a fixed reward, 3 for ore sales) |
| Quartz pillars | 8 |
| Ore | Ironstone on the red mesa; azurite on the blue mesa and in the flooded Sunken Pit |
| Ore paint strokes | 62 ironstone, 98 azurite |
| Cliffs | 272 cliff profiles, about 9.6 km of cliff edge |
| Lakes and water | Boulder Lake, Mire Lake, the north lake hollow, the flooded Sunken Pit and the bog |
| Springs and drains | 23 |
| Hand-placed trees | 319 (117 pine, 109 birch, 93 oak) |
| Forest brush strokes | 901 (pine, birch and oak) |
| Rock brush strokes | 486 |
| Vegetation strokes | 12,697 (grass, flowers, hay, scrub, heath) |
| Sell point | Paved truck road, a load-out hopper and two hooklift trucks with tippers that haul the ore away |
| Machines at the start | Hauler, excavator, truck, dirt bike |
| Attachments | Wheeled crusher, rock claw, 3 small pipes |
| Recipe rows | 24,134 |
| Versions built | 139 |

## How it was built

The map is generated, not hand-sculpted in the editor. Each version is a complete site folder built by Python scripts and checked in the game's editor before the next change. Claude (Claude Code) wrote and ran the scripts, loaded each version in the editor, and took the editor screenshots.

- `site/bog_foothills2/`: the released site (v139): the recipe (`bog_foothills2.toml`), the 16-bit heightmap, the ground cover image and the rock-field mask. Copy the folder into the game's `sites` folder to open it in the editor.
- `screenshots/`: the nine Workshop release shots.
- `flyover/flyover_stops.toml`: the camera stops behind the release screenshots, so the same shots can be taken again from the same angles. The pit mine shot had camera clipping painted out by hand afterwards.
- `skill/dirt-town-map-builder/`: the Claude skill used to design and build the map, with its reference docs (file format, cliffs, water, materials, trees and foliage, sell point, missions, quartz pillars, editor testing, and the lessons learned) and helper scripts (`dtmap.py`, `dtcliff.py`, `check_site.py`, `example_build.py`). It can be reused for other Dirt Town maps.
- `build-log/`: the build thread, one post per file from v1 to release, with its in-game shots and plans.

## Behind the scenes

- Built December 7 to 15, 2026 (9 days) with Claude Code, across 19 project threads.
- Worked on two PCs, one Windows and one Mac.
- 139 versions of the site.
- 121 editor screenshot passes, totaling 1,356 editor shots. Most versions were loaded in the game's editor and photographed before they were signed off.
- 1,506 images in all, counting plan maps, renders, flyover tests and the release shots.

## License

Foothills (the site files, screenshots, build log, flyover file and the map-builder skill) is licensed under [Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/). You may share and adapt it for non-commercial use with credit. See [LICENSE](LICENSE).

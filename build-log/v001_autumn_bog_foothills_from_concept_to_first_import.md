## v1 - Autumn Bog Foothills: from concept to first import
**The ask**

- A 1024 x 1024 m map (the game's max) for Dirt Town
- Mix of smooth ground and terraces, with terraces only where the ore is and along the haul routes
- Ore sits on the terrace faces: red ore, blue ore (azurite), blastable granite, and quartz pillars to dynamite
- A river running downhill, plus bogs and swamps
- Two sell points
- Get "90% of the way" there by generating the files, not by hand-editing in the editor

**Work done**

- Sketched 4 map concepts as contour maps, then picked Autumn Bog Foothills
- Scaled the 2 x 2 km design down to 1024 x 1024 m
- Generated a 16-bit heightmap (1 m per pixel, heights 1 to 103 m) in Python
- Terraced ore zones: red ore in 6 m steps, blue ore in 8 m steps, granite in 12 m steps
- Carved a river that only ever runs downhill, plus three bogs
- Read the game's own save files to learn the site file format
- Wrote the first site file: weather plus a heightmap import row

**Result**

- The map loaded, but only 512 x 512 m, and the terrain looked extreme

**What we learned**

- The game only lists sites made with its own "New site" button. A folder created by hand never shows up.
- The heightmap import row format worked on the first guess
- The map size does not come from the heightmap

![v1a_design_2km_concept_1](images/v1a_design_2km_concept_1.jpg)

![v1a_design_2km_concept_2](images/v1a_design_2km_concept_2.jpg)

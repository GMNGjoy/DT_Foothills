## v49 - The blocked water start
**The ask**

- My mission idea: the bog should become a lake, but the water is not flowing. Fill the upper lake by redirecting the north-east spring (which should come from a small pond), grade the river west from the upper lake, unblock the north creek, and block the west outflow so the lake reaches its final level
- On cards: build revision 3, creek 2.5 m3/s, river 5 m3/s, shallow and drivable creeks

**Work done**

- Four blockages built into the start state. A dam alone does nothing here, because the bog is the lowest basin and water goes round any bank. So each blockage is a bank plus somewhere else for the water to go: the map edge, or a side pit with a drain spring behind a lip
- Trees cleared before the forest floor row beside every bed, lip and pit that has to hold a height
- All heights are surface heights: heightmap + 30 m + the cover layer

**Result**

- ✅ Loaded. The drain springs were written in a form the game had never shown us. It does not know that key, so it loads the row as a level spring at 0 m, and a level below the ground drains. That is how the pits worked
- ❌ My notes: the upper lake should start almost empty, the stream beds look drawn with overlapping circles, and streams should not have sand edges

**What we learned**

- When the game does not know a setting, it fails quietly. Check what it actually did, not what you asked for

-# Next: an empty upper lake and smooth stream beds

![v49_start_01_whole_map_aerial](images/v49_start_01_whole_map_aerial.jpg)

![v49_start_07_upper_lake_aerial](images/v49_start_07_upper_lake_aerial.jpg)

![v49_blocked_water_start_four_areas_plan](images/v49_blocked_water_start_four_areas_plan.png)

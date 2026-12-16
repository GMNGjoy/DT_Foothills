## v76 - Playtest notes (issue #16)
**The ask**
My v75 playtest notes: move the pillar nearest the spawn "amidst a forest", turn leftover gravel into granite or grass, fix the ridge at the blue mesa's foot, make the sand bar real sand, make every other pillar 50% less wide, smooth the sell point road, and tidy the map edges.

**Work done**

- Pillar C moved to (920, 25) in forest
- Leftover steep-ground gravel is now granite or grass, with foliage on the two named hills
- Blue mesa foot floor raised
- Sand bar at the north pond
- All pillars except the bog's and the blue mesa's half as wide, same heights
- Sell track hill lowered, its end curved east
- Edges: a north band by the sell point, forest on the east edge at the start, south edge forest thinned

**Result**
✅ Map loads in 29.4 s (13,855 rows, 12,747 trees planted), no warnings in the run log
✅ Pillar C stands among trees at its new spot
✅ Granite and foliage show on the hill near (680, 276)
✅ The north pond has a sand tongue where two basins meet
✅ Forest runs along the east edge at the start, with grass beside it
❌ One column under the forest at pillar (590, 63) still reads 0.5 m of gravel

**What we learned**
The gravel pass skips forest ground, so gravel can remain under the trees.

![v76_01_pillar_C_new_spot](images/v76_01_pillar_C_new_spot.jpg)

![v76_03_hill_680_276_granite_and_foliage](images/v76_03_hill_680_276_granite_and_foliage.jpg)

![v76_05_blue_mesa_foot](images/v76_05_blue_mesa_foot.jpg)

![v76_06_north_pond_sand_bar](images/v76_06_north_pond_sand_bar.jpg)

![v76_12_pillar_590_63_thinned](images/v76_12_pillar_590_63_thinned.jpg)

![v76_14_track_end_east](images/v76_14_track_end_east.jpg)

![v76_16_east_edge_start](images/v76_16_east_edge_start.jpg)

![v76_issue16_plan](images/v76_issue16_plan.png)

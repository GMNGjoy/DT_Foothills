## v4 - Blue ore, granite, quartz and water (first try)
**The ask**

- Fix the bare ground, cluster the rocks, and add the missing resources and water

**Work done**

- Soil layers row (topsoil, dirt, clay) and a second try at the cover layer format
- 7 blue ore (azurite) strokes, 3 m deep, on the knoll terraces
- 8 granite strokes, 5 m deep, on the southern cliffs
- 8 quartz pillars (7 to 11 m columns) raised in the heightmap, painted quartz
- Rocks clustered with a mask image instead of spread evenly
- 46 water level stamps and 3 springs for the river and bogs

**Result**

- ❌ The game crashed on load

**What we learned**

- The game log names the exact problem: `material 'blue_ore_2' is not in this site's table`
- A site has its own material list, and every material you paint must be on it

![v4_cover_and_resources_plan](images/v4_cover_and_resources_plan.jpg)

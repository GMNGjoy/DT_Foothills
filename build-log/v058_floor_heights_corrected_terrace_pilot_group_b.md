## v58 - Floor heights corrected (terrace pilot, group B)
**The ask**

- Fix the trench at the wall feet that v57 left: every floor read 0.6 to 0.8 m below its tread

**What we found**

- The ground surface in the game is the height file PLUS the cover layer (0.4 m of topsoil on these treads, 0.5 m of gravel on the old risers). v57 set the floors from the height file alone, so they ended lower than the ground beside them
- Checked against 17 readings on two tread lines: beyond the floor, game surface = heightmap + 30 m + cover, within 0.02 to 0.15 m

**Work done**

- v57 with the floor heights corrected: each floor point is set at heightmap + 30 m + cover thickness at the floor's outer edge, + 0.05 m (the tool cuts about that much under the path height)
- The generator's check now compares against that surface. It is still a check on files: what the cliff tool does at the edge is only known from the game

**Result**

- ✅ Loaded in the editor in under 20 seconds with no error
- ✅ East hill, same line as v57: floor 57.20 m (v57: 56.72 m), tread 57.20 to 57.23 m out to 3 m, then falling to 56.94 m at the lip
- ✅ West hill: floor 51.33 m against tread 51.33 m, falling to 51.24 m at the lip
- ✅ No continuous dark trench along the wall feet in the low shots, and the parallel dark lines in the aerials are gone
- ❌ One reading on the west line, 2.4 m from the foot, still reads 51.65 m, about 0.3 m above the tread on both sides of it
- ❌ Dark-brown patches are still scattered on the treads

**What we learned**

- Measure the surface the game builds, not the file we write. The cover layer changes every height

-# Next: the remaining bump on the west line and the dark tread patches

![v58_01_group_B_aerial_high](images/v58_01_group_B_aerial_high.jpg)

![v58_03_east_hill_along_wall_low](images/v58_03_east_hill_along_wall_low.jpg)

![v58_06_east_hill_wall_feet](images/v58_06_east_hill_wall_feet.jpg)

![v58_05_west_hill_along_walls_low](images/v58_05_west_hill_along_walls_low.jpg)

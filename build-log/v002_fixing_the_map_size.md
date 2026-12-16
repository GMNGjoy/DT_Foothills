## v2 - Fixing the map size
**The ask**

- Get the full 1024 m map and true heights in game

**Work done**

- Added a `site_rect` row to set the map extent to 1024 x 1024 m
- Re-centred the heightmap so it lines up with that extent

**Result**

- Full-size map, heights looking right in game

**What we learned**

- `site_rect` sets the map size, not the heightmap
- The coordinate system: game x is the image column, and game z is the image row minus 896 (z runs north to south)
- Once that mapping was right, everything placed by coordinates landed where planned

![v2_heightmap_1024_3d](images/v2_heightmap_1024_3d.jpg)

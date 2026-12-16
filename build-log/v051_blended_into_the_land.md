## v51 - Blended into the land
**The ask**

- The upper lake's border looks like random same-sized dots overlapping. Stop painting with a perfectly round brush, the game has many randomly shaped ones. The streams are boring: one round brush at one size, chiseled out of the terrain, with the same depth all the way. Blend what we added so it looks like it belongs

**Work done**

- Brushes: paint and plant rows take a brush shape, a rotation and a jitter (random variation in rotation, size and strength). Mud and sand now use rough, ragged shapes and plants use blobby ones, in three sizes at scattered positions and angles
- Height filters: the beach bands are loose, irregular strokes clipped to their height range, so their edges follow the land instead of beading
- Streams: the width changes along each bed, there are pools below the grade line, and the banks ease into the land over 6 to 15 m. The regraded river meanders a few meters either side of its old line
- The swallow-hole springs now use the level the editor itself shows for a drain (-1000 m). Nothing here changes a crest, plug, pad, sill, lip or water level

**Result**

- ✅ My take: better than before
- ❌ My take: it still feels forced, because the same few brushes keep showing up at the same few sizes, especially round the bog

**What we learned**

- A varied shape list only helps if each stroke picks a different one

-# Next: a polish pass with far more brush variety (v52, in review)

![v51_01_whole_map_aerial](images/v51_01_whole_map_aerial.jpg)

![v51_04_wet_stream_pond_to_east_edge_low](images/v51_04_wet_stream_pond_to_east_edge_low.jpg)

![v51_blended_four_areas_plan](images/v51_blended_four_areas_plan.png)

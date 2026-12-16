## v10 - Rolled back, keeping the fixes
**Work done**

- Rolled back to v8 and applied only the soil and water fixes
- Deleted the old hand-made test map (backed up first), and renamed this one to **bog_foothills**
- Packaged everything learned into a reusable Claude skill: workflow, file format, design rules, a map-building library and a checker that catches the crashes above
- Every version is archived in Git

**Result**

- ✅ Water, grass, forests, red and blue ore, pads, sell point 1 and spawn, all loading clean

**Next up**

- Planning the southern mesa properly before building it
- Valley-style sell points, missions, and the second sell point

-# Built with Claude: Python-generated heightmap and site files, checked in game through the editor and its log

![v10_in_game](images/v10_in_game.jpg)

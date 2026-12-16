# Materials: the 16-slot table, ground layers and paint

## The table

```toml
[site]
materials = ["sand", "gravel", "asphalt", "ice", "snow", "rock", "roadmix", "concrete", "duff", "topsoil", "dirt",
             "quartz", "quartz_gravel", "rusty_ore", "blue_ore_2"]
```

- **16 at most.** More is fatal at load ("the materials storage holds 16").
- **Every material any row uses must be listed** (paint, cover, layers, cliff `rock_material`, tasks). A missing one is
  fatal ("material 'x' is not in this site's table"); the log names it.
- **The game needs some materials listed even if no row uses them.** Slot tests removed one at a time and the editor
  stopped with "error material ...": `ice`, `snow`, `topsoil`, `roadmix`, and `quartz_gravel` whenever `quartz` is in
  the table (the game names it as quartz's fines). Our notes also list `asphalt` and `concrete` as required; they were
  kept, not tested one by one. Budget ~7 fixed slots and plan the rest.
- `check_site.py` catches the cap and missing materials before the game does.

## Names (what the player sees)

| Material | Player name / use |
|---|---|
| `rusty_ore` | ironstone, red ore |
| `blue_ore_2` | azurite, the only blue ore |
| `blue_ore` | NOT azurite: an old name the game reads as `rusty_ore` (walls drew red, COLUMN read rusty_ore) |
| `rock` | granite, blastable stone; crushes to gravel |
| `quartz` (+ `quartz_gravel`) | quartz pillars and their fines |
| `dirt`, `clay` | render the same colour side by side |
| `duff`, `topsoil` | dark ground; look identical to a player |
| `sand`, `gravel`, `roadmix` | beaches, pads, tracks |

Other names seen in sites: moraine, heath, scrub, sand_bed, rockmix, rusty_ore_2. Test before relying on them.

## How we stayed under 16

- **Merge what looks the same.** `clay` and `dirt` drew the identical colour, so every clay row became dirt and the slot
  was freed (base layer `["dirt"]`, 18.6 m, same total thickness so no height moved).
- **One ore per colour.** Separate deposits of the same ore are separate places, not separate materials; missions tell
  them apart by location (missions.md).
- **Reuse cover classes.** The cover image can map several values to the same material.
- Do not add a material for a look that paint, plants or a cliff's `rock_material` can give.

## Ground: base layers, cover image, paint

- `site_set kind = "layers"` lists soil **bottom to top**: `["clay", "dirt", "topsoil"]` puts topsoil on top. Reversed
  puts clay on the surface and topsoil 17 m down.
- `cover` row: an RGB PNG (1 px = 1 m) whose values 1 to N pick a material + thickness from the row's lists. **It adds
  that thickness to the surface height** (e.g. sand 0.5, dirt 0.3/0.4, duff 0.4, gravel 0.5, rock 1.0). Use the per-cell
  value whenever you compute a height. Tiny specks of a thicker class (1 to 4 m) read in game as "raised square slabs":
  fix them in the image.
- `paint` replaces material to `thickness` deep at right angles to the surface (into a cliff face) and does not change the
  height. Options: `radius`, `hardness`, `taper`, `brush`, `yaw_deg`, `jitter`, `slope_min_deg`, `slope_max_deg`,
  `height_min`, `height_max` (game heights).
- **Coverage:** a soft stamp fully replaces the ground only out to ~half its radius. For a full change, stamps on a grid
  no wider than 0.4 x radius (2 m grid for radius ~4) and check coverage in the generator. Irregular-brush stamps are
  decoration; never count them as coverage.
- **Paint strips plants.** Replant over the stamp centres grown by the full radius (dense soft pass first, then ragged
  passes), or a bare band with a sharp edge shows.
- Paint rows act on the finished ground, cliff faces included, wherever they sit in the recipe (cliffs.md).
- `forest_floor` lays thick topsoil with a duff film under tree stands, up to ~12 m beyond the trees on open hills.

## Dark ground rule (a reviewer's pass mark; the default unless the person says otherwise)

Duff and topsoil read as the same dark ground. Keep it only under water, in dry river beds, and under forest. Elsewhere
grass grows straight on dirt/clay. Remove dark ground **at its source** (base layers, cover classes, paint rows), never by
covering it with grass. At most ~10 % dark-looking ground on open hills. Exceptions are the person's call (one map kept
a bare patch partly covered by heath, scrub and flowers).

## Ore on the map

- Ore walls: the cliff row's `rock_material` (cliffs.md). Paint along a face: thickness red 2 to 4 m, blue 3 m, rock 5 m+.
- Ore must not be bare where it should be hidden: cap it with a plain band above a height.
- Missions count sold ore by material; see missions.md for one deposit vs several.

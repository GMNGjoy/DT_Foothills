# Testing a build in the editor

The person judges on what the screen shows. A file check passing is not a result.

## Before the load

- Run `scripts/check_site.py <folder>`; render a preview from the file's own rows.
- Write down predictions: what is new and unseen, what each shot should show, the heights the COLUMN panel should read.
- Deploy to a scratch site name when testing something risky (never overwrite the real site with a test).
  Generators take an optional scratch name and write `name = "..."` plus a `view_set` framing the change.
- If the editor has the site open, leave without saving first, or the editor may overwrite your file.

## One pass

1. Start the game once (through Steam: `steam://rungameid/5275590`; a direct `dirttown.exe` start may exit at once).
   A Steam "Cloud Out of Date" dialog: choose Play anyway. Editor work does not touch saves.
2. Click the site, check the job ticket shows the expected name, EDIT, wait for the load (30 to 70 s; log line
   `site '...' loaded in N ms`).
3. Take ALL screenshots in this one load. Mostly side-on views: camera ~90 deg to the hillside, 10 to 20 m up, faces
   visible; at most 1 or 2 aerials. Hover the COLUMN panel for heights and layers (zoom in before trusting a reading).
   For water: read, tick Run, wait 3 to 6 min, read again. For the Map tab picture: PLAY (test drive), pause, capture.
4. Leave WITHOUT saving: Esc, then LEAVE (never SAVE AND LEAVE). Then quit the game and confirm it is not running.
5. Name shots by version and what they show, e.g. `v128_03_tier3_lip_face76_side.jpg`. Archive each pass in the repo
   (`previews/editor_shots/<version>/`).

## Reading the log

`...\Dirt Town\dirttown.log` (previous run `dirttown.prev.log`, older runs in `log\`): row count, each image loaded and
its size, roads and poles, trees planted, `[rocks] throws N`, load time, any `fatal:` line, "edit log ... clamped",
and jobs "skipped". A crash on LEAVE or exit (0xc0000005 "while decompressing") is a game bug, not the map; nothing is saved.

## Test maps and Steam Cloud

- Site folders deleted while the game is closed come back: Steam Cloud downloads them again at the next start.
- Delete test maps **while the game is running** (start it, wait ~20 s, delete, then close the game). Steam's
  `logs\cloud_log.txt` then shows "Delete OK" for each file. Saves are keyed by folder: `saves\player-<folder>.save`.
- The job ticket's DELETE removes the folder AND its play saves; RENAME changes only the `name` line.

## Working method

- One change per version; one trial build for anything the game cannot be asked about.
- When a reading contradicts the plan, find the cause in the file before changing anything, and say whether the cause is
  confirmed or only likely.
- When a place is described and not marked, ask where before building. When it is marked on an image, measure it from
  landmarks and say how sure the measurement is.
- Report what the screen shows, honestly. Never call something working unless it matches what was asked.

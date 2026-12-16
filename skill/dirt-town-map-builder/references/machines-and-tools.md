# Machines, folders and tools

The one-pass test routine, Steam Cloud and test-map deletion are in `editor-testing.md`.

## Folders on the game PC (Windows)

- Sites: `C:\Users\<user>\AppData\Roaming\Dirt Town\<steam id>\sites\<name>\`.
- Log: `C:\Users\<user>\AppData\Roaming\Dirt Town\dirttown.log`, with the previous run in `dirttown.prev.log`.
- Saves: `...\<steam id>\saves\`. Workshop downloads: `...\<steam id>\workshop\<item id>\`.
- Install: `C:\Program Files (x86)\Steam\steamapps\common\Dirt Town\` (exe `dirttown.exe`). The safety checks
  refused folder access here, so don't try to work around that. Get material names from saves and Workshop
  sites instead.

Connect `C:\Users\<user>\AppData\Roaming\Dirt Town` as the working folder. Everything you need is under it.

## Moving files (Claude desktop bridge)

- Read: list the folder (`device_list_dir`), then stage files into the cloud workspace (`device_stage_files`).
- Write: commit files from the workspace outputs folder to the exact device path (`device_commit_files`), with
  `expectedMtimeMs` from your last listing, so you never overwrite an editor save you have not seen.
- There is no delete. Ask the person to delete files, or leave old images in place.
- If the PC does not answer, it is asleep, off, or the Claude desktop app is closed. Say so. Don't retry more
  than once.

## Launching the game and taking screenshots (computer use)

1. The game must be a Start menu app. Pinning it to the taskbar is not enough. Ask the person to copy a
   `dirttown.exe` shortcut into `shell:programs` (Win+R, then `shell:programs`). It then lists as `dirttown.exe`.
2. Resolve and request access to `dirttown.exe` (one approval), then open it. The start screen shows the
   SITE REGISTER list.
3. Click the site name, and the job ticket card shows. Click EDIT and wait ~30 s for the load.
4. Before pressing keys, click empty sky in the game window to give it keyboard focus.
5. Camera: holding W moves forward, and E seems to rise or pull back. Left-drag does not rotate. For exact
   framing, write a `view_set` row before loading.
6. The COLUMN panel follows the mouse: hover and zoom into the panel to read exact heights and layers.
7. To leave without saving: Esc, then LEAVE. Do this before writing new files while the site is open.
8. Release the computer-use lock when done.
9. Ask for borderless or windowed mode. Exclusive fullscreen can capture as black.

The editor also writes `<name>.overview.jpg` each time it saves: a free whole-map view.

## Sharing

The Workshop item needs the site published from the job ticket card (PUBLISH). Large maps (1024 m) may need the
game's staging or beta branch for players on the regular build: a Workshop author reported this, and
players asked why they only see 128 x 128.


## Editor passes for water (added 2026-12-12)

- The editor's bottom bar has a Run box. Water stands still until it is ticked. A water pass reads once after the
  load, ticks Run, waits three to six minutes and reads again, and says in its notes whether Run was on.
- One load per pass, all shots in it, leave with LEAVE (never SAVE AND LEAVE), then quit and check the game is
  not running.
- The game often crashes on LEAVE or on exit (exception 0xc0000005 in `dirttown.exe`, "while decompressing"; 14
  times in the log from Dec 4 to Dec 12, 2026, on every map size). It is not caused by the map. Nothing is saved.
  Note it and carry on.
- The Map tab's picture: start the editor's PLAY test drive and capture the pause screen.
- The game's program text is a good source for what a setting means: search the strings in `dirttown.exe`.
- Other people's maps are a source of working row forms: the person's own editor-made sites under `sites\`, and
  workshop maps under `workshop\<id>\`.

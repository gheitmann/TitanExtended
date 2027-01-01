# Titan Extended for MediaPortal 1.39

## Original project

- Original repository: https://www.team-mediaportal.com/extensions/skins/widescreen/titan-extended
- Original author(s): ncoH
- Licence: No licence file in the original package; no licence is claimed. All rights remain with the author.
- This repository is an unofficial MediaPortal 1.39 port maintained by the
  Mediaportal-Plugin-Team. All credit for the original work remains with its authors.

Unofficial port of **Titan Extended** (upstream 5.0.1.125 by *ncoH*) to MediaPortal
1.39, x86 and x64. Titan Extended adds windows to the Titan skin that ships with
MediaPortal 1.39: IMDb+, My Films, BrowseTheWeb, GlobalSearch, MyExtensions2,
Rockstar and the **DWHD Home** and **Christmas** themes.

It only **adds** files to `%Skin%\Titan` - it never replaces core Titan files.

## Status

| Item | Value |
|---|---|
| Version | 5.0.1.127 (port) |
| Upstream base | 5.0.1.125 (master) |
| Package | `TitanExtended-5.0.1.127-MP139.mpe1`, 157 files |
| Requirement | MediaPortal 1.39 with the bundled Titan skin |
| Architecture | AnyCPU - one package for x86 and x64 |
| Extended skin check | 0 errors with `scripts/check_titan_skin.py --extended` from the MediaPortal-1 Titan branch |
| Verified themes | `DWHD Home` and `Christmas` load in the 1.39 x64 client; 2 baseline engine warnings, 0 missing controls |

## What the port changes

- **Fonts:** upstream still referenced five names Titan 1.39 does not define
  (`font8`, `font9`, `font16`, `font24` and `mediastream10tc`). 42 references in
  9 files now use defined fonts; `font18` and `Segoe Light18` found by the extended
  check were mapped to `TitanLight16`.
- **Themes:** both themes carry `<version>1.4.0.0</version>` to match Titan's
  `references.xml`. Missing DWHD Home resources were supplied from the
  DefaultWideHD skin in the MediaPortal repository or mapped to existing Titan
  assets; missing compat window control 99 (`_videoWindow`) was added to
  `Themes/DWHD Home/BasicHome.xml`.
- **Stock files removed:** older copies of stock Titan 1.39 files are not
  installed: `settings.xml`, `settings.menu.xml`, `GlobalSearch.Music.xml`,
  `GlobalSearch.Music.Details.xml`, the Pandora/overlay/button images and
  `hover_worldweather.png`. 5.0.1.127 also drops the 28 files that the stock
  Titan skin now ships itself: the plugin layouts for MyFilms, MyLyrics,
  MyExtensions2, IMDb+, PowerControl, SleepControl and SubCentral, the plugin
  media for IMDb+, MyFilms, MovingPictures, MP-TVSeries, SubCentral and Trakt
  and `common.window.background.xml`. The core Titan skin keeps its own files.
- **Upstream parity:** synced with upstream master 5.0.1.125, including the
  Rockstar window (`rockstar.xml`).
- **Extended checks:** `MediaPortal-1/scripts/check_titan_skin.py` accepts
  `--extended <TitanExtended checkout>` and validates additional windows, themes,
  fonts, textures, imports and duplicate stock replacements together with Titan.
  The upstream master currently reports 153 errors (undefined fonts, missing
  theme textures, stock file replacements); this port reports 0 errors.
- **Package:** built via MpeCore-compatible manifest; `Force to uninstall on
  update = no`; `tools/make_indexed.py` regenerates the indexed manifest headlessly.

## Install

MediaPortal Configuration -> Extensions -> **File -> Install package** ->
`TitanExtended-5.0.1.126-MP139.mpe1`.

Nothing appears in a menu by itself: windows show up when the matching plugin
is installed (IMDb+, My Films, BrowseTheWeb, GlobalSearch, Extensions, Rockstar).
To use a theme, open the Titan skin settings and pick **DWHD Home** or
**Christmas**.

## Verification

| Check | Result |
|---|---|
| Combined Titan + TitanExtended check | PASS, 0 errors, 3 baseline duplicate-window warnings plus documented plugin layout gaps |
| Stock-file replacements | 0 |
| `DWHD Home` / `Christmas` runtime | theme loaded; 1 RSS baseline error, 2 engine warnings, 0 missing controls |
| Package | 157 payload files, 20.478.489 bytes, SHA-256 `b5309daf...53953dc` |

Credits: Titan Extended by **ncoH**; port, resource fixes and packaging by
gheitmann. Titan skin by **Joost** and the MediaPortal team.

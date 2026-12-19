# Titan Extended for MediaPortal 1.39

Unofficial port of **Titan Extended** (upstream 5.0.1.5 by *ncoH*) to MediaPortal
1.39, x86 and x64. Titan Extended adds windows to the Titan skin that ships with
MediaPortal 1.39: IMDb+, My Films, BrowseTheWeb, GlobalSearch, MyExtensions2 and
the **DWHD Home** Basic Home theme.

It only **adds** files to `%Skin%\Titan` - it never replaces Titan's own files.

## Status

| Item | Value |
|---|---|
| Version | 5.0.1.7 (port) |
| Package | `TitanExtended-5.0.1.7-MP139.mpe1`, 177 files |
| Requirement | MediaPortal 1.39 with the bundled Titan skin |
| Architecture | AnyCPU - one package for x86 and x64 |
| Verified in | MediaPortal 1.39 x64 client (`Skin is Titan using theme DWHD Home`) |

## What the port changes

- **Fonts:** Titan defines `font1`, `font2`, `font10`-`font14`, `font22`, the bold
  variants and `TitanLight*`. Titan Extended referenced five names that do not
  exist and would have rendered with MediaPortal's fallback: `font8`, `font9`,
  `font16`, `font24` and `mediastream10tc`. 42 references in 9 files now point at
  the nearest defined font (`font8` -> `font11`, `font9` -> `font12`,
  `font16` -> `TitanLight16`, `font24` -> `font22`, `mediastream10tc` -> `font10`).
- **Themes:** both themes (`DWHD Home`, `Christmas`) carry `<version>1.4.0.0`,
  matching Titan's `references.xml`, so MediaPortal keeps them instead of falling
  back to "Skin default".
- **Window files:** 39 skin XML plus 138 images, audited against the installed
  Titan 1.39 skin: 0 parse errors, 0 images above the 1920 px texture limit, no
  unknown fonts or missing imports outside plugin-provided assets.
- **Stock files removed:** the upstream 5.0.1.5 archive carried 27 older copies of
  files that Titan 1.39 already ships (`settings.xml`, `settings.menu.xml` and 25
  `Media` images). Installing them replaced the 1.39 Settings window with an older
  layout that references an undefined `SettingsToggleButton` style and hardcodes
  the English label `Extras`. The package no longer contains them, so Titan 1.39
  keeps its own files.
- **Package:** built through MpeCore, `Sections` copied from the original package,
  `Force to uninstall on update = no`.

## Install

MediaPortal Configuration -> Extensions -> **File -> Install package** ->
`TitanExtended-5.0.1.7-MP139.mpe1`.

Nothing appears in a menu by itself: the windows show up when the matching plugin
is installed (IMDb+, My Films, BrowseTheWeb, GlobalSearch, Extensions). To use the
theme, open the Titan skin settings and pick **DWHD Home**.

## Not ported

- The upstream package has no license file; rights stay with ncoH (see
  `NOTICE.md`).
- My Films is not available for MediaPortal 1.39 (see the compatibility list), so
  its windows are carried but cannot be exercised in the client.

## Verification

| Check | Result |
|---|---|
| Audit against installed Titan 1.39 | 0 parse errors, 0 images > 1920 px |
| Delta audit (add-on vs Titan) | +57 XML, +120 images, +201 window IDs (plugin windows); no stock file replaced |
| Theme acceptance | log: `Main: Skin is Titan using theme DWHD Home` |
| Skin errors with the add-on installed | none (the only errors in the run are the known test-client plugin constructors MyMenu/MySleepTimer) |
| Package index | `installable=177`, payload 177 files, SHA-256 in `dist/*.sha256` |

Credits: Titan Extended by **ncoH**; port, font mapping and packaging by
gheitmann. Titan skin by **Joost** and the MediaPortal team.

# NOTICE

Titan Extended for MediaPortal 1.39 is an unofficial community port.

## Original project

- Name: Titan Extended
- Version used as the base: 5.0.1.125 (master), originally ported from 5.0.1.5
- Author: ncoH
- Distribution: MediaPortal extension repository
  (https://www.team-mediaportal.com/extensions/skins/widescreen/titan-extended)
- Support: https://forum.team-mediaportal.com/forums/titan-skin-feedback.644/
- License: the original package contains no license file. No license is claimed
  here; all rights in the original design, artwork and XML remain with ncoH. This
  repository only carries the changes needed for MediaPortal 1.39 and the
  packaging metadata.

## Changes made for this port

1. Font references in 9 XML files (42 occurrences) remapped to font names that the
   MediaPortal 1.39 Titan skin defines:
   `font8` -> `font11`, `font9` -> `font12`, `font16` -> `TitanLight16`,
   `font24` -> `font22`, `mediastream10tc` -> `font10`.
2. Theme versions verified against Titan's `references.xml` (`1.4.0.0`).
3. Packaging metadata rebuilt for 1.39: new extension id, English description,
   `Sections` copied from the original package, `Force to uninstall on update`
   set to `no`, dependency on MediaPortal 1.4.0.0 and the 1.4.0.0 skin engine.
4. 27 files removed that the upstream package shipped as older copies of stock
   Titan 1.39 files (`settings.xml`, `settings.menu.xml`, 25 `Media` images).

5. Upstream master sync (5.0.1.125) and compatibility fixes:
   - added `rockstar.xml`;
   - removed remaining stock file overrides (`GlobalSearch.Music*.xml`,
     `button_shutdown_*`, `hover_worldweather.png`);
   - supplied missing DWHD Home/MyFilms resources from DefaultWideHD or mapped
     references to existing Titan assets;
   - mapped `font18` and `Segoe Light18` to `TitanLight16`, fixed
     `common.overlays.xml` import and added hidden DWHD Home control 99.

## Third-party rights

- Titan skin: MediaPortal team / Joost - shipped with MediaPortal, not included
  here.
- MediaPortal is a trademark of its respective owners. This port is not
  affiliated with or endorsed by the MediaPortal team.

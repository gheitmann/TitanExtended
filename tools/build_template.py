# -*- coding: utf-8 -*-
"""Builds the MediaPortalExtension.xml for the Titan Extended 1.39 port.

Single skin group (%Skin%\\Titan - the add-on only adds files, it never replaces
Titan's own), Sections and icon parameters copied from the original 5.0.1.5
package, Force to uninstall = no.
"""
from __future__ import annotations

import copy
import os
import uuid
import xml.etree.ElementTree as ET
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TREE = os.path.join(ROOT, "tree", "skin", "Titan")
ORIGINAL = os.path.join(ROOT, "_incoming", "Titan-Extended-5.0.1.5.mpe1")
OUT = os.path.join(ROOT, "packaging", "template.xml")
NS = uuid.UUID("7f1c9a52-4d8e-4b1e-9d21-3f6a8c2b5e10")
SKIN_DEST = r"%Skin%\Titan"

VERSION = (5, 0, 1, 127)


def relpath(path: str) -> str:
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


def version(parent: ET.Element, major: int, minor: int, build: int, revision: int) -> ET.Element:
    for tag, value in (("Major", major), ("Minor", minor), ("Build", build), ("Revision", revision)):
        ET.SubElement(parent, tag).text = str(value)
    return parent


def dependency(items: ET.Element, kind: str, minimum, maximum, warn_only: bool, message: str) -> None:
    item = ET.SubElement(items, "DependencyItem")
    ET.SubElement(item, "Type").text = kind
    ET.SubElement(item, "Id")
    version(ET.SubElement(item, "MinVersion"), *minimum)
    version(ET.SubElement(item, "MaxVersion"), *maximum)
    ET.SubElement(item, "WarnOnly").text = "true" if warn_only else "false"
    ET.SubElement(item, "Message").text = message
    ET.SubElement(item, "Name").text = kind
    ET.SubElement(item, "Condition").text = "None"


def original_sections() -> ET.Element:
    with zipfile.ZipFile(ORIGINAL) as archive:
        root = ET.fromstring(archive.read("MediaPortalExtension.xml"))
    return copy.deepcopy(root.find("Sections"))


def main() -> None:
    files = []
    for dirpath, _, names in os.walk(TREE):
        for name in sorted(names):
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, TREE)
            files.append((relpath(full), SKIN_DEST + "\\" + rel))
    files.sort(key=lambda f: f[1].lower())

    root = ET.Element("PackageClass")
    ET.SubElement(root, "Version").text = "2.0"

    deps = ET.SubElement(ET.SubElement(root, "Dependencies"), "Items")
    message = ("Titan Extended targets MediaPortal 1.39 and the Titan skin that ships with it. "
               "Install Titan first; this package only adds files and never replaces Titan's own.")
    dependency(deps, "MediaPortal", (1, 4, 0, 0), (1, 999, 999, 999), True, message)
    dependency(deps, "Installer", (1, 4, 0, 0), (1, 999, 999, 999), True, message)
    dependency(deps, "Skin", (1, 4, 0, 0), (1, 4, 0, 0), False, "Requires MP skin engine 1.4.0.0.")

    root.append(original_sections())

    general = ET.SubElement(root, "GeneralInfo")
    ET.SubElement(general, "Name").text = "Titan Extended 5.0.1.127 (MP 1.39)"
    ET.SubElement(general, "Id").text = str(NS)
    ET.SubElement(general, "Author").text = "ncoH; 1.39 port by gheitmann"
    ET.SubElement(general, "HomePage").text = "https://github.com/gheitmann/TitanExtended"
    ET.SubElement(general, "ForumPage").text = "https://forum.team-mediaportal.com/forums/titan-skin-feedback.644/"
    ET.SubElement(general, "UpdateUrl")
    version(ET.SubElement(general, "Version"), *VERSION)
    ET.SubElement(general, "ExtensionDescription").text = (
        "Titan Extended - additional windows for the Titan skin: IMDb+, My Films, BrowseTheWeb, "
        "GlobalSearch, MyExtensions2, Rockstar and the 'DWHD Home' Basic Home theme. Unofficial "
        "MediaPortal 1.39 port (x86 and x64), original by ncoH.")
    ET.SubElement(general, "VersionDescription").text = (
        "5.0.1.127: Titan now owns the plugin layouts and plugin media itself; removed the 28 files that the "
        "stock Titan skin ships (plugin layouts for MyFilms, MyLyrics, MyExtensions2, IMDb+, PowerControl, "
        "SleepControl, SubCentral, plugin media for IMDb+, MyFilms, MovingPictures, MP-TVSeries, SubCentral "
        "and Trakt, plus common.window.background.xml). "
        "Checked together with the overhauled Titan skin via scripts/check_titan_skin.py --extended: 0 errors, "
        "0 stock replacements. "
        "5.0.1.126: synced with upstream master 5.0.1.125 (adds Rockstar window); "
        "removed the remaining stock Titan 1.39 overrides (GlobalSearch.Music, GlobalSearch.Music.Details, "
        "button_shutdown_focus/nofocus, hover_worldweather); supplied missing DWHD Home and MyFilms assets "
        "from DefaultWideHD or mapped them to Titan assets; fixed font18/Segoe Light18 to TitanLight16, "
        "common.overlays.xml to common.overlay.xml and added the missing DWHD Home video preview control 99. "
        "Checked together with the overhauled Titan skin via scripts/check_titan_skin.py --extended: 0 errors. "
        "5.0.1.7: 27 stock Titan 1.39 files that the upstream package carried as older copies are no longer installed: "
        "settings.xml, settings.menu.xml (older layout with an undefined SettingsToggleButton style) and 25 Media images; "
        "the package only adds files to the Titan skin folder. "
        "5.0.1.6: MediaPortal 1.39 port. Font references updated to names Titan 1.39 defines "
        "(font8 -> font11, font9 -> font12, font16 -> TitanLight16, font24 -> font22, "
        "mediastream10tc -> font10; 42 references in 9 files). Theme versions verified against "
        "Titan's references.xml (1.4.0.0). Package only adds files to %Skin%\\Titan. "
        "5.0.1.5: last upstream release by ncoH.")
    ET.SubElement(general, "DevelopmentStatus").text = "Stable"
    ET.SubElement(general, "OnlineLocation")
    ET.SubElement(general, "ReleaseDate").text = "2026-12-24T00:00:00"
    ET.SubElement(general, "Tags").text = "skin,titan,extension"
    ET.SubElement(general, "Location")
    ET.SubElement(general, "PlatformCompatibility").text = "AnyCPU"

    params = ET.SubElement(ET.SubElement(general, "Params"), "Items")
    for name, value, kind in (("Icon", "", "File"),
                              ("Online Icon", "", "String"),
                              ("Configuration file", "", "Template"),
                              ("Online Screenshots", "", "String"),
                              ("Force to uninstall on update", "no", "Bool")):
        param = ET.SubElement(params, "SectionParam", Name=name)
        ET.SubElement(param, "Value").text = value
        ET.SubElement(param, "ValueType").text = kind

    items = ET.SubElement(ET.SubElement(root, "Groups"), "Items")
    group = ET.SubElement(items, "GroupItem", Name="Skin files")
    ET.SubElement(group, "DisplayName").text = "Skin files"
    ET.SubElement(group, "DefaulChecked").text = "true"
    ET.SubElement(group, "Description").text = "Additional windows, media and the DWHD Home theme"
    file_items = ET.SubElement(ET.SubElement(group, "Files"), "Items")
    for local, destination in files:
        name = os.path.basename(local)
        item = ET.SubElement(file_items, "FileItem",
                             InstallType="CopyFile", SystemFile="false", Modified="true")
        ET.SubElement(item, "Param1")
        ET.SubElement(item, "UpdateOption").text = (
            "NeverOverwrite" if name.lower() == "skinsettings.xml" else "AlwaysOverwrite")
        ET.SubElement(item, "LocalFileName").text = local
        uid = uuid.uuid5(NS, local)
        ET.SubElement(item, "ZipFileName").text = "Installer{CopyFile}\\{%s}-%s" % (uid, name)
        ET.SubElement(item, "DestinationFilename").text = destination

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    ET.ElementTree(root).write(OUT, encoding="utf-8", xml_declaration=True)
    print("%d payload entries -> %s" % (len(files), OUT))


if __name__ == "__main__":
    main()

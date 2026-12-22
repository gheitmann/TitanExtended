"""Generate packaging/indexed.xml from packaging/template.xml.

MpeCore adds UniqueFileList and project metadata when it opens a template; this
script reproduces that shape for headless builds so tools/package.py can verify
payload and UniqueFileList agreement.
"""
from __future__ import annotations

import copy
import os
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "packaging", "template.xml")
INDEXED = os.path.join(ROOT, "packaging", "indexed.xml")


def main() -> None:
    root = ET.parse(TEMPLATE).getroot()
    old = ET.parse(INDEXED).getroot() if os.path.exists(INDEXED) else None
    # Groups first, then Sections/Dependencies/GeneralInfo/UniqueFileList, matching MpeCore output.
    groups = root.find("Groups")
    if old is not None:
        for tag in ("PluginDependencies", "ProjectSettings", "IsSkin"):
            node = old.find(tag)
            if node is not None and root.find(tag) is None:
                root.append(copy.deepcopy(node))
    ufl = ET.SubElement(root, "UniqueFileList")
    items = ET.SubElement(ufl, "Items")
    for item in root.findall("./Groups/Items/GroupItem/Files/Items/FileItem"):
        cp = copy.deepcopy(item)
        cp.set("Condition", "None")
        items.append(cp)
    if root.find("ProjectSettings") is None:
        ps = ET.SubElement(root, "ProjectSettings")
        ET.SubElement(ps, "FolderGroups")
    if root.find("IsSkin") is None:
        ET.SubElement(root, "IsSkin").text = "false"
    ET.ElementTree(root).write(INDEXED, encoding="utf-8", xml_declaration=True)
    print(f"{len(items)} FileItems -> {INDEXED}")


if __name__ == "__main__":
    main()

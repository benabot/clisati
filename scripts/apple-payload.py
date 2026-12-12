"""Check an expanded Clisati product and its lsbom -p fmugsc output."""

from pathlib import Path
import stat
import sys
import xml.etree.ElementTree as ET


PACKAGE = "io.github.benabot.clisati"
EXPECTED = {
    ".": "40755", "./bin": "40755", "./bin/clisati": "100755",
    "./share": "40755", "./share/doc": "40755", "./share/doc/clisati": "40755",
    "./share/doc/clisati/LICENSE": "100644",
    "./share/doc/clisati/THIRD_PARTY_NOTICES.md": "100644",
}


def require(condition):
    if not condition:
        raise SystemExit("Unexpected Installer component, metadata, BOM or payload")


def regular(path):
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1)
    return info


def entries(path):
    require(stat.S_ISDIR(path.lstat().st_mode))
    return {item.name for item in path.iterdir()}


def verify_product(root):
    require(entries(root) == {"Distribution", "component.pkg"})
    component = root / "component.pkg"
    require(entries(component) == {"PackageInfo", "Bom", "Payload"})
    for path in (root / "Distribution", component / "PackageInfo", component / "Bom"):
        regular(path)
    distribution = ET.parse(root / "Distribution").getroot()
    require(distribution.tag == "installer-gui-script")
    options = distribution.find("options")
    require(options is not None and options.get("require-scripts") == "false")
    require(not any(node.tag in {"script", "installation-check", "volume-check"}
                    for node in distribution.iter()))
    refs = list(distribution.iter("pkg-ref"))
    require(all(ref.get("id") == PACKAGE for ref in refs))
    require([ref.text.strip() for ref in refs if ref.text and ref.text.strip()] == ["#component.pkg"])
    info = ET.parse(component / "PackageInfo").getroot()
    require(info.tag == "pkg-info" and info.get("identifier") == PACKAGE
            and info.get("version") == "0.0.0" and info.get("install-location") == "/usr/local"
            and info.find(".//scripts") is None)
    return component / "Payload"


def verify_payload(payload, rows):
    # pkgbuild may record empty AppleDouble metadata for exact payload siblings.
    # These are never allowed as actual extracted paths.
    metadata = {name.rsplit("/", 1)[0] + "/._" + Path(name).name: mode
                for name, mode in EXPECTED.items() if name != "."}
    seen = set()
    for row in rows:
        path, mode, uid, gid, size, checksum = row.rstrip("\n").split("\t")
        require(path not in seen and uid == gid == "0")
        seen.add(path)
        if path in metadata:
            require(mode == metadata[path] and size == checksum == "0")
            continue
        require(EXPECTED.get(path) == mode)
        item = payload / path
        if mode == "40755":
            require(stat.S_ISDIR(item.lstat().st_mode))
        else:
            require(str(regular(item).st_size) == size)
        require(format(item.lstat().st_mode, "o") == mode)
    require(EXPECTED.keys() <= seen)
    # Check each known directory without following unexpected entries or links.
    for path, mode in EXPECTED.items():
        if mode == "40755":
            require(entries(payload / path) == {Path(p).name for p in EXPECTED
                                                if p != "." and Path(p).parent == Path(path)})


if __name__ == "__main__":
    verify_payload(verify_product(Path(sys.argv[1])), sys.stdin)

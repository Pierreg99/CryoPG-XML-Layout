"""Resolve simple Android @string references from trusted local resource XML."""
from lxml import etree
from .core import parse
ANDROID = "{http://schemas.android.com/apk/res/android}"


def resolve_strings(layout, resources):
    root, table = parse(layout), parse(resources)
    if table.tag != "resources":
        raise ValueError("Expected resources root")
    values = {}
    for item in table.findall("string"):
        if len(item) or not item.get("name"):
            raise ValueError("Only simple named strings are supported")
        if item.get("name") in values:
            raise ValueError("Duplicate string resource")
        values[item.get("name")] = item.text or ""
    missing = set()
    for element in root.iter():
        if isinstance(element.tag, str):
            for key, value in list(element.attrib.items()):
                if key.startswith(ANDROID) and value.startswith("@string/"):
                    name = value[8:]
                    if name in values:
                        element.set(key, values[name])
                    else:
                        missing.add(name)
    return etree.tostring(root, encoding="utf-8"), sorted(missing)

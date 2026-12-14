"""Explicit, lossy mappings; unmapped information is reported."""
from lxml import etree
from .core import parse, inspect_layout

MAP = {
    "TextView": "Header", "TextBlock": "Header", "Label": "Header",
    "Button": "Button", "Card": "Card", "Header": "Header",
}
ANDROID = "{http://schemas.android.com/apk/res/android}"


def map_generic(data):
    source = parse(data)
    result = etree.Element("Layout", title=source.get("title") or source.get("Title") or "Imported")
    unmapped = []
    mapped = 0
    for node in source.iter():
        if not isinstance(node.tag, str):
            continue
        name = etree.QName(node).localname
        if name in MAP:
            text = node.get("text") or node.get("Text") or node.get("Content") or node.get(ANDROID+"text") or ""
            etree.SubElement(result, MAP[name], text=text)
            mapped += 1
        else:
            unmapped.append(name)
        for key in node.attrib:
            if key not in {"text", "Text", "Content", ANDROID+"text"}:
                unmapped.append(name+"@"+key)
    return {"xml": etree.tostring(result, encoding="unicode"), "source": inspect_layout(data)["platform"],
            "mapped_elements": mapped, "unmapped": unmapped,
            "confidence": "partial" if unmapped else "limited",
            "warning": "Flattened layout: not a lossless conversion"}

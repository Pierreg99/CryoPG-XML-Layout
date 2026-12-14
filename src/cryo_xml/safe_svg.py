"""Conservative static SVG subset. Reject unsupported features, never repair."""
from lxml import etree
from .core import parse

SVG = "http://www.w3.org/2000/svg"
ELEMENTS = {"svg", "g", "rect", "circle", "ellipse", "line", "polyline", "polygon", "path", "text", "title", "desc"}
ATTRS = {"viewBox", "width", "height", "x", "y", "x1", "x2", "y1", "y2", "cx", "cy", "r", "rx", "ry", "d", "points", "fill", "stroke", "stroke-width", "opacity", "transform", "font-size", "text-anchor"}


def sanitize_svg(data):
    root = parse(data)
    if root.tag != f"{{{SVG}}}svg":
        raise ValueError("Expected SVG root")
    for element in root.iter():
        if not isinstance(element.tag, str):
            raise ValueError("Non-element SVG node forbidden")
        name = etree.QName(element)
        if name.namespace != SVG or name.localname not in ELEMENTS:
            raise ValueError("Unsupported SVG element")
        for key, value in element.attrib.items():
            if key not in ATTRS or any(token in value.lower() for token in ("url", "\\", "javascript", "data:", "@")):
                raise ValueError("Unsupported SVG attribute")
    # Serialize root only, dropping document-level processing instructions.
    return etree.tostring(root, encoding="utf-8", with_tail=False)

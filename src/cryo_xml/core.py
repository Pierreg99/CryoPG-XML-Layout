"""Safe-by-default XML parsing and read-only layout inspection."""
from lxml import etree

MAX_BYTES = 1_000_000
MAX_NODES = 10_000
MAX_DEPTH = 64
XSD = "http://www.w3.org/2001/XMLSchema"
XSL = "http://www.w3.org/1999/XSL/Transform"


def parse(data: bytes):
    if len(data) > MAX_BYTES:
        raise ValueError("XML exceeds size limit")
    parser = etree.XMLParser(resolve_entities=False, load_dtd=False,
                             no_network=True, huge_tree=False)
    root = etree.fromstring(data, parser)
    if root.getroottree().docinfo.doctype:
        raise ValueError("DOCTYPE is forbidden")
    stack = [(root, 1)]
    count = 0
    while stack:
        node, depth = stack.pop()
        count += 1
        if count > MAX_NODES or depth > MAX_DEPTH:
            raise ValueError("XML structure exceeds limits")
        stack.extend((child, depth + 1) for child in node)
    return root


def validate(data: bytes, trusted_schema: bytes):
    """Validate using a trusted standalone XSD, without external references."""
    schema = parse(trusted_schema)
    for name in ("include", "import", "redefine", "override"):
        if schema.findall(f".//{{{XSD}}}{name}"):
            raise ValueError("External schema composition is forbidden")
    etree.XMLSchema(schema).assertValid(parse(data))
    return True


def transform(data: bytes, trusted_stylesheet: bytes):
    """Run a trusted local XSLT 1.0 stylesheet. Not an untrusted code sandbox."""
    style = parse(trusted_stylesheet)
    for name in ("include", "import"):
        if style.findall(f".//{{{XSL}}}{name}"):
            raise ValueError("External stylesheet composition is forbidden")
    run = etree.XSLT(style, access_control=etree.XSLTAccessControl.DENY_ALL)
    return bytes(run(parse(data)))


def inspect_layout(data: bytes):
    root = parse(data)
    q = etree.QName(root)
    ns = q.namespace or ""
    if ns == "http://schemas.microsoft.com/winfx/2006/xaml/presentation":
        platform = "xaml"
    elif ns == "http://www.w3.org/2000/svg":
        platform = "svg"
    elif ns == "http://www.w3.org/1999/xhtml":
        platform = "xhtml"
    elif "http://schemas.android.com/apk/res/android" in root.nsmap.values():
        platform = "android"
    elif any((v or "").startswith("http://javafx.com/fxml") for v in root.nsmap.values()):
        platform = "fxml"
    elif q.localname == "ui" and root.get("version"):
        platform = "qt"
    else:
        platform = "generic"
    def node(element):
        name = etree.QName(element)
        return {"tag": name.localname, "namespace": name.namespace,
                "attributes": dict(element.attrib), "text": element.text or "",
                "children": [node(c) for c in element if isinstance(c.tag, str)]}
    return {"platform": platform, "root": node(root)}

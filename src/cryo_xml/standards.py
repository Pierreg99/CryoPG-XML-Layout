"""Additional bounded XML tooling. Schemas and expressions must be trusted."""
from io import BytesIO
from xml.sax import make_parser, handler
from lxml import etree, isoschematron
from .core import parse

RNG = "http://relaxng.org/ns/structure/1.0"
SCH = "http://purl.oclc.org/dsdl/schematron"
XSL = "http://www.w3.org/1999/XSL/Transform"


def xpath(data, expression, namespaces=None):
    """Trusted XPath 1.0; return JSON-compatible scalar or node values."""
    if len(expression) > 1024:
        raise ValueError("XPath expression exceeds limit")
    result = parse(data).xpath(expression, namespaces=namespaces or {}, smart_strings=False)
    if isinstance(result, list):
        return [etree.tostring(v, encoding="unicode", with_tail=False)
                if isinstance(v, etree._Element) else v for v in result]
    return result


def sax_events(data):
    """Return SAX events for an already bounded, DTD-free input."""
    parse(data)
    events = []
    class Collector(handler.ContentHandler):
        def startElement(self, name, attrs):
            events.append(("start", name, dict(attrs.items())))
        def endElement(self, name):
            events.append(("end", name))
    parser = make_parser()
    parser.setFeature(handler.feature_external_ges, False)
    parser.setFeature(handler.feature_external_pes, False)
    parser.setContentHandler(Collector())
    parser.parse(BytesIO(data))
    return events


def relaxng(data, trusted_schema):
    schema = parse(trusted_schema)
    for name in ("include", "externalRef"):
        if schema.tag == f"{{{RNG}}}{name}" or schema.findall(f".//{{{RNG}}}{name}"):
            raise ValueError("External Relax NG references forbidden")
    etree.RelaxNG(schema).assertValid(parse(data))
    return True


def schematron(data, trusted_schema):
    """Restricted standalone ISO Schematron; trusted rules only."""
    schema = parse(trusted_schema)
    if schema.findall(f".//{{{SCH}}}include") or schema.findall(f".//{{{XSL}}}*"):
        raise ValueError("External or embedded XSLT rules forbidden")
    # Conservative restriction: no document() calls or foreign elements.
    for element in schema.iter():
        if isinstance(element.tag, str):
            if etree.QName(element).namespace != SCH:
                raise ValueError("Foreign Schematron element")
            if any("document" in value.lower() for value in element.attrib.values()):
                raise ValueError("External document access forbidden")
    compiled = isoschematron.Schematron(schema, include=False, expand=False,
                                       store_xslt=True)
    runner = etree.XSLT(compiled.validator_xslt, access_control=etree.XSLTAccessControl.DENY_ALL)
    report = runner(parse(data))
    return not bool(report.xpath("//*[local-name()='failed-assert']"))

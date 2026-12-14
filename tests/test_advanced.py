import unittest
from pathlib import Path
from lxml import etree
from cryo_xml.core import validate
from cryo_xml.standards import xpath, sax_events, relaxng, schematron
from cryo_xml.safe_svg import sanitize_svg
from cryo_xml.mapping import map_generic
from cryo_xml.ai import generate_layout, LocalTemplateProvider
from cryo_xml.advanced_cli import main

ROOT = Path(__file__).resolve().parents[1]
def read(path):
    return (ROOT / path).read_bytes()

class AdvancedTests(unittest.TestCase):
    def test_xpath(self):
        self.assertEqual(xpath(b"<x><a>v</a></x>", "string(/x/a)"), "v")
        self.assertEqual(xpath(b'<x xmlns="urn:x"/>', "count(/p:x)", {"p":"urn:x"}), 1)
    def test_sax(self):
        self.assertEqual(sax_events(b'<x a="1"/>'), [("start","x",{"a":"1"}),("end","x")])
        with self.assertRaises(ValueError):
            sax_events(b"<!DOCTYPE x><x/>")
    def test_relaxng(self):
        schema = read("schemas/layout.rng")
        self.assertTrue(relaxng(read("examples/generic/layout.xml"), schema))
        with self.assertRaises(etree.DocumentInvalid):
            relaxng(b"<Layout/>", schema)
        with self.assertRaises(ValueError):
            relaxng(b"<x/>", b'<externalRef xmlns="http://relaxng.org/ns/structure/1.0" href="file:///tmp/x"/>')
    def test_schematron(self):
        schema = read("schemas/layout.sch")
        self.assertTrue(schematron(read("examples/generic/layout.xml"), schema))
        self.assertFalse(schematron(b"<Layout/>", schema))
    def test_schematron_external(self):
        with self.assertRaises(ValueError):
            schematron(b"<Layout/>", b'<schema xmlns="http://purl.oclc.org/dsdl/schematron"><include href="file:///tmp/x"/></schema>')
    def test_svg(self):
        self.assertIn(b"<svg", sanitize_svg(read("examples/svg/layout.svg")))
        for child in ('<script/>','<image href="https://example.com"/>','<rect onload="x"/>','<rect fill="url(x)"/>','<foreignObject/>'):
            with self.subTest(child=child), self.assertRaises(ValueError):
                sanitize_svg(('<svg xmlns="http://www.w3.org/2000/svg">'+child+'</svg>').encode())
    def test_map(self):
        result = map_generic(read("examples/android/res/layout/activity_main.xml"))
        self.assertEqual(result["mapped_elements"], 2)
        self.assertTrue(result["unmapped"])
        self.assertTrue(validate(result["xml"].encode(), read("schemas/layout.xsd")))
    def test_ai_consent_and_validation(self):
        schema = read("schemas/layout.xsd")
        with self.assertRaises(PermissionError):
            generate_layout("hello", LocalTemplateProvider(), schema)
        self.assertTrue(validate(generate_layout("<script>", LocalTemplateProvider(), schema, consent=True), schema))
        class Bad:
            def generate(self, prompt):
                return b"<!DOCTYPE x><x/>"
        with self.assertRaises(ValueError):
            generate_layout("hello", Bad(), schema, consent=True)
    def test_tokens(self):
        self.assertTrue(validate(read("examples/generic/tokens.xml"), read("schemas/tokens.xsd")))
    def test_cli_no_consent(self):
        self.assertEqual(main(["generate-local","hello",str(ROOT/"schemas/layout.xsd")]),1)

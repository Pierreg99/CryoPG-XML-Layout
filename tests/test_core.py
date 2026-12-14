import unittest
from pathlib import Path
from lxml import etree
from cryo_xml import parse, validate, transform, inspect_layout
from cryo_xml.cli import main

ROOT = Path(__file__).resolve().parents[1]
def read(path):
    return (ROOT / path).read_bytes()

class CoreTests(unittest.TestCase):
    def test_platforms(self):
        for path, kind in [
            ("generic/layout.xml", "generic"), ("android/res/layout/activity_main.xml", "android"),
            ("xaml/MainWindow.xaml", "xaml"), ("fxml/Main.fxml", "fxml"),
            ("qt/main.ui", "qt"), ("svg/layout.svg", "svg"), ("xhtml/index.xhtml", "xhtml")
        ]:
            with self.subTest(path=path):
                self.assertEqual(inspect_layout(read("examples/" + path))["platform"], kind)

    def test_ast(self):
        result = inspect_layout(b'<Layout><Card text="hi"/></Layout>')
        self.assertEqual(result["root"]["children"][0]["attributes"]["text"], "hi")

    def test_valid(self):
        self.assertTrue(validate(read("examples/generic/layout.xml"), read("schemas/layout.xsd")))

    def test_invalid(self):
        with self.assertRaises(etree.DocumentInvalid):
            validate(b"<Layout/>", read("schemas/layout.xsd"))

    def test_transform(self):
        result = transform(read("examples/generic/layout.xml"), read("transforms/layout-to-text.xsl"))
        self.assertIn(b"Launch", result)

    def test_xxe(self):
        with self.assertRaises(ValueError):
            parse(b'<!DOCTYPE x [<!ENTITY xxe SYSTEM "file:///etc/passwd">]><x>&xxe;</x>')

    def test_utf16_doctype(self):
        with self.assertRaises(ValueError):
            parse('<!DOCTYPE x><x/>'.encode("utf-16"))

    def test_limits(self):
        with self.assertRaises(ValueError):
            parse(b"x" * 1000001)
        with self.assertRaises(ValueError):
            parse(b"<x>" * 65 + b"</x>" * 65)
        with self.assertRaises(ValueError):
            parse(b"<x>" + b"<a/>" * 10001 + b"</x>")

    def test_malformed(self):
        with self.assertRaises(etree.XMLSyntaxError):
            parse(b"<x>")

    def test_schema_import(self):
        with self.assertRaises(ValueError):
            validate(b"<x/>", b'<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"><xs:include schemaLocation="file:///tmp/x"/></xs:schema>')

    def test_xslt_import(self):
        with self.assertRaises(ValueError):
            transform(b"<x/>", b'<xsl:stylesheet xmlns:xsl="http://www.w3.org/1999/XSL/Transform" version="1.0"><xsl:include href="file:///tmp/x"/></xsl:stylesheet>')

    def test_xslt_access(self):
        with self.assertRaises(etree.XSLTApplyError):
            transform(b"<x/>", b'<xsl:stylesheet xmlns:xsl="http://www.w3.org/1999/XSL/Transform" version="1.0"><xsl:template match="/"><xsl:value-of select="document(\'file:///etc/passwd\')"/></xsl:template></xsl:stylesheet>')

    def test_cli(self):
        self.assertEqual(main(["validate", str(ROOT/"examples/generic/layout.xml"), str(ROOT/"schemas/layout.xsd")]), 0)
        self.assertEqual(main(["inspect", str(ROOT/"does-not-exist")]), 1)

if __name__ == "__main__":
    unittest.main()

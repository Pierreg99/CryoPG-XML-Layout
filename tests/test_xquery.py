import unittest
from cryo_xml.xquery import run_xquery

try:
    import saxonche
except ImportError:
    saxonche = None

class XQueryTests(unittest.TestCase):
    def test_unknown_query_rejected(self):
        with self.assertRaises(ValueError):
            run_xquery(b"<Layout/>", "doc('file:///etc/passwd')")
    @unittest.skipUnless(saxonche, "optional SaxonC not installed")
    def test_fixed_query(self):
        self.assertIn("2", run_xquery(b"<Layout><Card/><Button/></Layout>", "component-count"))
        self.assertIn("<component>hello</component>", run_xquery(b'<Layout><Card text="hello"/></Layout>', "component-texts"))

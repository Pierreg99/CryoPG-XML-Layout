import unittest
from cryo_xml.resources import resolve_strings

class ResourceTests(unittest.TestCase):
    def test_string(self):
        layout = b'<TextView xmlns:android="http://schemas.android.com/apk/res/android" android:text="@string/title"/>'
        result, missing = resolve_strings(layout, b'<resources><string name="title">Hello</string></resources>')
        self.assertIn(b'Hello', result)
        self.assertEqual(missing, [])
        self.assertEqual(resolve_strings(layout,b'<resources/>')[1], ["title"])
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            resolve_strings(b'<x/>', b'<resources><string name="a"/><string name="a"/></resources>')

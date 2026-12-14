import unittest
from pathlib import Path
from cryo_xml.core import parse

ROOT = Path(__file__).resolve().parents[1] / "native/android/app/src/main"
A = "{http://schemas.android.com/apk/res/android}"

class AndroidAccessibilityContract(unittest.TestCase):
    def test_launch_label_and_target(self):
        layout = parse((ROOT/"res/layout/activity_main.xml").read_bytes())
        button = next(e for e in layout.iter() if e.get(A+"id") == "@+id/launch")
        self.assertEqual(button.get(A+"text"), "@string/launch")
        self.assertGreaterEqual(int(button.get(A+"minHeight").removesuffix("dp")), 48)
        for folder in ("values","values-de"):
            strings = parse((ROOT/f"res/{folder}/strings.xml").read_bytes())
            self.assertTrue(strings.find("string[@name='launch']").text.strip())
    def test_heading(self):
        layout = parse((ROOT/"res/layout/activity_main.xml").read_bytes())
        title = next(e for e in layout.iter() if e.get(A+"id") == "@+id/title")
        self.assertEqual(title.get(A+"accessibilityHeading"), "true")

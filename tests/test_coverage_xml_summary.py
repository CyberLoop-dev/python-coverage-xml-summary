import tempfile
import unittest
from pathlib import Path
from coverage_xml_summary import summarize

class CoverageSummaryTests(unittest.TestCase):
    def test_reads_root_and_file_rates(self):
        xml = '''<?xml version='1.0'?><coverage line-rate='0.75' branch-rate='0.5' lines-valid='8' lines-covered='6'><packages><package><classes><class filename='a.py' line-rate='0.5' branch-rate='0.0'/></classes></package></packages></coverage>'''
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "coverage.xml"
            path.write_text(xml, encoding="utf-8")
            data = summarize(path)
            self.assertEqual(data["line_percent"], 75.0)
            self.assertEqual(data["files"][0]["line_percent"], 50.0)

if __name__ == "__main__":
    unittest.main()

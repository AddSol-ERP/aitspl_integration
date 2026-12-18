"""Standard DocTypes are synchronized from the app, not imported as fixtures."""

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1] / "aitspl_integration"


class DocTypeFixtureTests(unittest.TestCase):
	def test_fixture_contains_only_custom_doctypes(self):
		fixture = json.loads((ROOT / "fixtures" / "doctype.json").read_text())
		self.assertTrue(fixture)
		self.assertTrue(all(row.get("doctype") == "DocType" and row.get("custom") for row in fixture))

	def test_standard_logs_have_app_owned_definitions(self):
		for folder, name in (("punctuality_violation_log", "Punctuality Violation Log"), ("overtime_log", "Overtime Log")):
			path = ROOT / "aitspl_integration" / "doctype" / folder / f"{folder}.json"
			doc = json.loads(path.read_text())
			self.assertEqual(doc["name"], name)
			self.assertFalse(doc.get("custom"))


if __name__ == "__main__":
	unittest.main()

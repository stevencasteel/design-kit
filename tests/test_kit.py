"""Run from the repository root: python3 -m unittest discover tests"""
import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import backlog
import catalog
import kit


class KitTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = catalog.load_sources()
        cls.rules, cls.disciplines = catalog.load_rules(cls.sources)

    def test_generated_files_are_current(self):
        kit.check_files(kit.render_files(self.rules, self.sources, self.disciplines))

    def test_search_ranks_topic_matches_and_respects_domain(self):
        self.assertEqual(kit.search(self.rules, "coyote")[0]["id"], "RULE-04-009")
        self.assertEqual(kit.search(self.rules, "rule-04-009")[0]["id"], "RULE-04-009")
        found = kit.search(self.rules, "focus", "08")
        self.assertTrue(found and all(rule["id"].startswith("RULE-08-") for rule in found))
        self.assertEqual(kit.search(self.rules, "nosuchterm"), [])

    def test_broken_rules_are_rejected(self):
        for field, value in (("source_ids", []), ("source_ids", ["SRC-9999"]), ("symptom", "text"), ("topic", " ")):
            rule = copy.deepcopy(self.rules["RULE-04-009"])
            rule[field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                catalog.check_rule(rule, self.sources)

    def test_uncited_rule_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "RULE-04-999"):
            catalog.check_markdown({**self.rules, "RULE-04-999": {}}, self.disciplines)


class LeadLinksTest(unittest.TestCase):
    leads = [{"lead_id": "R01-01"}]

    def test_known_and_historical_leads_pass(self):
        rows = [{"id": "PUB-001", "lead_ids": ["R01-01", "R09-09"]}]
        backlog.check_leads(rows, self.leads, {"R09-09": ["PUB-001"]})

    def test_unknown_lead_fails(self):
        with self.assertRaisesRegex(ValueError, "Unknown lead"):
            backlog.check_leads([{"id": "PUB-001", "lead_ids": ["R09-09"]}], self.leads, {})

    def test_stale_historical_link_fails(self):
        with self.assertRaisesRegex(ValueError, "stale"):
            backlog.check_leads([], self.leads, {"R09-09": ["PUB-001"]})

    def test_table_text_is_escaped(self):
        self.assertEqual(backlog.link("a|b [c]", "https://x.test/(1)"), "[a&#124;b &#91;c&#93;](https://x.test/%281%29)")


if __name__ == "__main__":
    unittest.main()

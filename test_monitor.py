import unittest
from monitor import score_text, format_report

class TestMonitor(unittest.TestCase):
    def test_score_text_basic(self):
        text = "Odoo ERP integration with Python"
        keywords = {
            "odoo": 2,
            "erp": 2,
            "python": 1,
            "xbrl": 3,
        }
        total, matched = score_text(text, keywords)
        self.assertEqual(total, 5)  # odoo(2)+erp(2)+python(1)
        self.assertCountEqual(matched, ["odoo", "erp", "python"])

    def test_score_text_no_match(self):
        text = "No relevant keywords here."
        keywords = {"odoo": 2, "erp": 2}
        total, matched = score_text(text, keywords)
        self.assertEqual(total, 0)
        self.assertEqual(matched, [])

    def test_format_report(self):
        fresh = [
            {
                "source": "RemoteOK",
                "score": 3,
                "title": "[Company] Senior Engineer",
                "url": "https://example.com/job/1",
            },
            {
                "source": "HN",
                "score": 2,
                "title": "Interesting HN story",
                "url": "https://news.ycombinator.com/item?id=12345",
            },
        ]
        report = format_report(fresh, "11-28 12:23")
        expected_lines = [
            "海外机会雷达 · 11-28 12:23 · 命中 2 条",
            "（分数 = 关键词权重之和，越高越对口）",
            "",
            "· [RemoteOK 3分] [Company] Senior Engineer",
            "  https://example.com/job/1",
            "· [HN 2分] Interesting HN story",
            "  https://news.ycombinator.com/item?id=12345",
        ]
        self.assertEqual(report.splitlines(), expected_lines)

if __name__ == "__main__":
    unittest.main()
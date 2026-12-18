import unittest

from scripts.coverage_reconciliation import compare


class CoverageReconciliationTests(unittest.TestCase):
    def test_counts_without_implying_research_completion(self):
        publication = [
            {"date": "2026-10-10", "verifiedArticles": 3, "status": "partial"},
            {"date": "2026-10-11", "verifiedArticles": 0, "status": "pending"},
            {"date": "2026-10-12", "verifiedArticles": 1, "status": "partial"},
        ]
        research = [
            {"date": "2026-10-10", "verifiedArticles": 1, "archiveStatus": "partial"},
            {"date": "2026-10-12", "verifiedArticles": 1, "archiveStatus": "complete"},
            {"date": "2026-10-13", "verifiedArticles": 0, "archiveStatus": "pending"},
        ]
        rows = compare(publication, research)
        self.assertEqual([r["date"] for r in rows], [
            "2026-10-10", "2026-10-11", "2026-10-12", "2026-10-13"])
        self.assertEqual([r["issues"] for r in rows], [
            ["count_mismatch"], ["missing_research"], ["status_mismatch"], ["missing_publication"]])
        self.assertEqual(rows[1]["published_count"], 0)
        self.assertIsNone(rows[1]["research_count"])

    def test_matching_rows_do_not_produce_a_discrepancy(self):
        row = {"date": "2026-10-10", "verifiedArticles": 2}
        self.assertEqual(compare([dict(row, status="partial")], [
            dict(row, archiveStatus="partial")]), [])

    def test_duplicate_dates_are_rejected(self):
        row = {"date": "2026-10-10", "verifiedArticles": 2, "status": "partial"}
        with self.assertRaisesRegex(ValueError, "Duplicate publication date"):
            compare([row, row], [])

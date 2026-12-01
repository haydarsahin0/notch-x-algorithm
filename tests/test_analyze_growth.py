import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import analyze_growth  # noqa: E402


class TestAnalyzeGrowth(unittest.TestCase):
    def test_loads_seeded_experiments(self) -> None:
        items = analyze_growth.load_experiments()
        self.assertGreaterEqual(len(items), 4)

    def test_summarizes_and_recommends(self) -> None:
        sample = [
            {
                "category": "cold_dm_offer",
                "outcome": "loss",
                "metrics": {"impressions": 1, "replies": 1, "follows": 0, "profile_clicks": 0, "claims": 0},
            },
            {
                "category": "spotlight_under_100",
                "outcome": "win",
                "metrics": {"impressions": 1200, "replies": 14, "follows": 9, "profile_clicks": 38, "claims": 3},
            },
            {
                "category": "build_in_public",
                "outcome": "pending",
                "metrics": {},
            },
        ]
        stats = analyze_growth.summarize_by_category(sample)
        recs = analyze_growth.recommend_adjustments(stats)
        self.assertTrue(any("[KILL] 'cold_dm_offer'" in r for r in recs))
        self.assertTrue(any("[SCALE] 'spotlight_under_100'" in r for r in recs))
        self.assertTrue(any("[WAIT] 'build_in_public'" in r for r in recs))


if __name__ == "__main__":
    unittest.main()

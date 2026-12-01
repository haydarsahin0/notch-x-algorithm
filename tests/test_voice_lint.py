import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import voice_lint  # noqa: E402
import x_hot_radar  # noqa: E402


class TestVoiceLint(unittest.TestCase):
    def test_clean_human_main_tweet_passes(self) -> None:
        res = voice_lint.lint_draft(
            "Spent 2 hours fixing iPad header overflow today. Shipped it, moving on.",
            kind="main",
        )
        self.assertEqual(res.errors, [])

    def test_flags_ai_buzzwords(self) -> None:
        res = voice_lint.lint_draft(
            "Thrilled to announce our revolutionary next-gen protocol! LFG!",
            kind="main",
        )
        self.assertTrue(any("revolutionary" in e for e in res.errors))
        self.assertTrue(any("lfg" in e for e in res.errors))

    def test_flags_external_link_in_main_but_allows_in_reply(self) -> None:
        main_res = voice_lint.lint_draft("Check out our app https://notchprotocol.org", kind="main")
        self.assertTrue(any("External URL" in e for e in main_res.errors))

        reply_res = voice_lint.lint_draft("Check out our app https://notchprotocol.org", kind="reply")
        self.assertEqual(reply_res.errors, [])

    def test_flags_em_dash_and_emoji_spam(self) -> None:
        res = voice_lint.lint_draft("Building on Base — shipping fast 🚀🔥💎", kind="main")
        self.assertTrue(any("Em-dash" in e for e in res.errors))
        self.assertTrue(any("emojis" in e for e in res.errors))

    def test_flags_over_char_limits(self) -> None:
        res_280 = voice_lint.lint_draft("a" * 281, kind="main", max_chars=280)
        self.assertTrue(any("Too long" in e for e in res_280.errors))
        res_default = voice_lint.lint_draft("a" * 421, kind="main")
        self.assertTrue(any("Too long" in e for e in res_default.errors))

    def test_x_hot_radar_urls(self) -> None:
        url = x_hot_radar.build_url('"on base" within_time:1h', live=True)
        self.assertTrue(url.startswith("https://x.com/search?"))
        self.assertIn("f=live", url)


if __name__ == "__main__":
    unittest.main()

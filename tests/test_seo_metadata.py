import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class SeoMetadataTests(unittest.TestCase):
    def test_ticket_guides_have_reference_page_schema(self) -> None:
        for page in ("goa-ticket-format.html", "kerala-ticket-format.html"):
            with self.subTest(page=page):
                markup = (ROOT / page).read_text(encoding="utf-8")
                schemas = [
                    json.loads(block)
                    for block in re.findall(
                        r'<script type="application/ld\+json">(.*?)</script>',
                        markup, re.DOTALL,
                    )
                ]
                reference = [schema for schema in schemas if schema.get("@type") == "WebPage"]
                self.assertEqual(len(reference), 1)
                self.assertEqual(reference[0]["url"], f"https://fortunadelclub.com/{page}")
                self.assertEqual(reference[0]["publisher"]["@id"], "https://fortunadelclub.com/#organization")
                self.assertNotIn("datePublished", reference[0])
                self.assertNotIn("dateModified", reference[0])
                self.assertEqual(sum(schema.get("@type") == "BreadcrumbList" for schema in schemas), 1)

    def test_legal_pages_have_social_preview_metadata(self) -> None:
        for page in ("privacy-policy.html", "terms-of-use.html", "responsible-participation.html"):
            with self.subTest(page=page):
                markup = (ROOT / page).read_text(encoding="utf-8")
                self.assertIn('property="og:image" content="https://fortunadelclub.com/assets/og-image.jpg"', markup)
                self.assertIn('name="twitter:card" content="summary_large_image"', markup)

    def test_weekly_sources_distinguish_schedules_from_results(self) -> None:
        markup = (ROOT / "kerala-weekly.html").read_text(encoding="utf-8")
        self.assertRegex(markup, r'href="https://www\.lotteryagent\.kerala\.gov\.in/"[^>]*>official upcoming draw schedules</a>')
        self.assertRegex(markup, r'href="https://www\.lotteryagent\.kerala\.gov\.in/result/public/"[^>]*>official results</a>')
        self.assertIn('href="https://statelottery.kerala.gov.in/index.php/lottery-result-view"', markup)


if __name__ == "__main__":
    unittest.main()

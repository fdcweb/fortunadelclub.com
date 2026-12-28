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

    def test_goa_monthly_distinguishes_recurring_schedule_and_completed_draw(self) -> None:
        markup = (ROOT / "goa-monthly.html").read_text(encoding="utf-8")
        self.assertIn('"dateModified": "2026-12-28"', markup)
        self.assertIn('<strong>Last Updated:</strong> December 28, 2026', markup)
        self.assertIn('<strong>Official result checked:</strong> December 28, 2026', markup)
        self.assertLess(markup.index("Recurring Draw Schedule"), markup.index("Historical First Draw"))
        self.assertIn("monthly draw on the third Tuesday at 6:30 PM", markup)
        self.assertIn("not an announcement of a future draw date", markup)
        self.assertIn("first Rajshree 300 draw for 17 February 2026", markup)
        self.assertIn("Draw No. 11, held on 15 December 2026 at 6:30 PM", markup)
        self.assertIn(
            "https://statelotteries.goa.gov.in/wp-content/uploads/2026/12/15-Dec-26-0630-PM.pdf",
            markup,
        )

    def test_kerala_weekly_uses_verified_current_draw_time_consistently(self) -> None:
        markup = (ROOT / "kerala-weekly.html").read_text(encoding="utf-8")
        self.assertIn('"dateModified": "2026-12-28"', markup)
        self.assertIn(
            "official LOTIS upcoming-draw schedule checked on 28 December 2026 lists the current weekly draws at 3:00 PM IST",
            markup,
        )
        self.assertEqual(markup.count("<td>3:00 PM IST</td>"), 7)
        self.assertNotIn("indicative", markup)

    def test_bumper_search_intent_metadata_and_links(self) -> None:
        hub = (ROOT / "kerala-bumper.html").read_text(encoding="utf-8")
        br113 = (ROOT / "kerala-bumper" / "br-113.html").read_text(encoding="utf-8")
        self.assertIn(
            "Kerala Bumper Lottery Schedule – Current &amp; Upcoming Draws | FortunaDelClub",
            hub,
        )
        self.assertIn("id=\"ph-heading\">Kerala Bumper Lottery – <em>Current &amp; Upcoming Draws</em>", hub)
        self.assertIn(
            "Kerala bumper lottery calendar, upcoming draw dates, ticket details and official result references.",
            hub,
        )
        self.assertIn(
            '<meta name="robots" content="index,follow"/>',
            hub,
        )
        self.assertIn(
            '<link rel="canonical" href="https://fortunadelclub.com/kerala-bumper.html"/>',
            hub,
        )
        self.assertIn(
            'property="og:title" content="Kerala Bumper Lottery Schedule – Current &amp; Upcoming Draws | FortunaDelClub"',
            hub,
        )
        self.assertIn('href="/kerala-bumper/br-113.html"', hub)
        self.assertIn(
            "Kerala Christmas New Year Bumper 2026–27 (BR-113) – Draw Date &amp; Prize Details | FortunaDelClub",
            br113,
        )
        self.assertIn(
            '<link rel="canonical" href="https://fortunadelclub.com/kerala-bumper/br-113.html"/>',
            br113,
        )
        self.assertIn(
            'property="og:title" content="Kerala Christmas New Year Bumper 2026–27 (BR-113) – Draw Date &amp; Prize Details | FortunaDelClub"',
            br113,
        )
        self.assertIn('"dateModified": "2026-12-28"', hub)
        self.assertIn('"dateModified":"2026-12-28"', br113)
        self.assertIn('href="../kerala-bumper.html"', br113)
        self.assertIn("<strong>Draw date:</strong> 1 February 2027.", br113)
        self.assertIn("<strong>Draw time:</strong> 2:00 PM IST.", br113)


if __name__ == "__main__":
    unittest.main()

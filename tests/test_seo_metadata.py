import json
import re
import unittest
from html import escape
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class PageMetadataParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.titles: list[str] = []
        self.title_parts: list[str] = []
        self.in_title = False
        self.meta_tags: list[tuple[dict[str, str | None], str]] = []
        self.link_tags: list[dict[str, str | None]] = []
        self.headings: list[str] = []
        self.heading_parts: list[str] = []
        self.in_h1 = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        if tag == "title":
            self.in_title = True
            self.title_parts = []
        elif tag == "meta":
            self.meta_tags.append((attr_map, self.get_starttag_text() or ""))
        elif tag == "link":
            self.link_tags.append(attr_map)
        elif tag == "h1":
            self.in_h1 = True
            self.heading_parts = []

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data)
        if self.in_h1:
            self.heading_parts.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title" and self.in_title:
            self.titles.append("".join(self.title_parts))
            self.in_title = False
        elif tag == "h1" and self.in_h1:
            self.headings.append(" ".join(" ".join(self.heading_parts).split()))
            self.in_h1 = False


class SeoMetadataTests(unittest.TestCase):
    def test_goa_lottery_guides_have_approved_search_metadata(self) -> None:
        approved = {
            "goa-weekly.html": {
                "title": "Goa Rajshree 10 Lottery – Daily Draw Time & Prize Details",
                "description": (
                    "Explore Goa Rajshree 10 Evening weekly draws, the daily 5:40 PM "
                    "schedule, ₹10 ticket format, prize structure and official references."
                ),
                "canonical": "https://fortunadelclub.com/goa-weekly.html",
                "h1": "Rajshree 10 – Weekly Draw Schedule",
            },
            "goa-monthly.html": {
                "title": "Goa Rajshree 300 Monthly Lottery – Draw Date & Prizes",
                "description": (
                    "Check the Goa Rajshree 300 monthly lottery schedule, third-Tuesday "
                    "draw time, ₹300 ticket details, prize structure and official references."
                ),
                "canonical": "https://fortunadelclub.com/goa-monthly.html",
                "h1": "Rajshree 300 – Monthly Draw Information",
            },
        }

        for page, expected in approved.items():
            with self.subTest(page=page):
                markup = (ROOT / page).read_text(encoding="utf-8")
                parser = PageMetadataParser()
                parser.feed(markup)

                def values(name: str, attribute: str = "name") -> list[str | None]:
                    return [
                        attrs.get("content")
                        for attrs, _ in parser.meta_tags
                        if attrs.get(attribute) == name
                    ]

                self.assertEqual(parser.titles, [expected["title"]])
                self.assertEqual(values("description"), [expected["description"]])
                self.assertEqual(values("og:title", "property"), [expected["title"]])
                self.assertEqual(values("og:description", "property"), [expected["description"]])
                self.assertEqual(
                    [link.get("href") for link in parser.link_tags if link.get("rel") == "canonical"],
                    [expected["canonical"]],
                )
                self.assertEqual(values("robots"), ["index,follow"])
                self.assertEqual(parser.headings, [expected["h1"]])

                twitter_titles = values("twitter:title")
                twitter_descriptions = values("twitter:description")
                if twitter_titles:
                    self.assertEqual(twitter_titles, [expected["title"]])
                if twitter_descriptions:
                    self.assertEqual(twitter_descriptions, [expected["description"]])

                title_markup = re.search(r"<title\b[^>]*>(.*?)</title\s*>", markup, re.IGNORECASE | re.DOTALL)
                self.assertIsNotNone(title_markup)
                self.assertEqual(title_markup.group(1), escape(expected["title"], quote=False))
                if "&" in expected["title"]:
                    og_title = next(
                        raw for attrs, raw in parser.meta_tags
                        if attrs.get("property") == "og:title"
                    )
                    self.assertIn(f'content="{escape(expected["title"], quote=True)}"', og_title)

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
        self.assertIn("third Tuesday of every month at 6:30 PM IST onwards", markup)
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
        self.assertEqual(markup.count(">3:00 PM</td>"), 7)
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

    def test_bumper_overviews_use_consistent_draw_statuses(self) -> None:
        for page in ("index.html", "draws.html"):
            markup = (ROOT / page).read_text(encoding="utf-8")
            for number in range(107, 114):
                with self.subTest(page=page, number=number):
                    row = re.search(rf"<tr>.*?<td(?: [^>]*)?>BR-{number}</td>.*?</tr>", markup, re.DOTALL)
                    self.assertIsNotNone(row)
                    status = "Upcoming draw" if number == 113 else "Draw Completed"
                    self.assertIn(status, row.group())
                    self.assertNotRegex(row.group(), r"(?i)result status unverified|archived draw reference")

        hub = (ROOT / "kerala-bumper.html").read_text(encoding="utf-8")
        cards = re.findall(r'<div class="update-card">(.*?)</div>', hub, re.DOTALL)
        for number in range(107, 114):
            with self.subTest(page="kerala-bumper.html", number=number):
                matches = [card for card in cards if f"BR-{number}" in card]
                self.assertEqual(len(matches), 1)
                self.assertIn("Upcoming draw" if number == 113 else "Draw Completed", matches[0])
        self.assertIn('<h2 class="section-title">Completed Draws</h2>', hub)
        self.assertLess(hub.index("BR-113: Christmas"), hub.index("Completed Draws"))
        self.assertIn("Pooja BR 2026 (BR112) — Prize Structure (Ticket ₹300) — Draw Completed", hub)
        updates = (ROOT / "fdc-updates.html").read_text(encoding="utf-8")
        self.assertIn("Pooja Bumper 2026 – Draw Completed", updates)
        self.assertNotIn("results announcements", updates)
        self.assertNotIn("Official results are available for verification", updates)

    def test_completed_bumper_references_preserve_scheme_and_sources(self) -> None:
        schemes = {
            107: ("₹400", "br107.pdf"),
            108: ("₹250", "br-108.pdf"),
            109: ("₹300", "br109.pdf"),
            110: ("₹250", "br110.pdf"),
            111: ("₹500", "onam_bumper_structure.pdf"),
            112: ("₹300", "GO-BR-112.pdf"),
        }
        for number, (price, gazette) in schemes.items():
            with self.subTest(number=number):
                markup = (ROOT / "kerala-bumper" / f"br-{number}.html").read_text(encoding="utf-8")
                card = re.search(r'<article class="info-card"><h2>Draw Completed</h2>(.*?)</article>', markup)
                self.assertIsNotNone(card)
                self.assertIn("https://www.lotteryagent.kerala.gov.in/result/public/", card.group())
                self.assertIn(f"<strong>Ticket price:</strong> {price}", markup)
                self.assertIn(f"https://statelottery.kerala.gov.in/images/pdf/prize-structure/{gazette}", markup)
                self.assertIn("https://statelottery.kerala.gov.in/index.php/lottery-result-view", markup)
                self.assertIn('class="wa-floating wa-cta"', markup)
                self.assertIn("919645049039", markup)
                self.assertIn('data-cta-position="after-hero"', markup)
                self.assertIn("We do not sell lottery tickets", markup)
                self.assertNotRegex(markup, r"(?i)result.{0,30}(?:unverified|not verified|still requires confirmation)")
                self.assertNotRegex(markup, r'(?i)<table[^>]*(?:winning|results?)')
                self.assertNotRegex(markup, r"(?i)winning (?:number|ticket)\s*:\s*[A-Z0-9]")
                if number == 107:
                    self.assertIn("Scheduled draw date:</strong> 24 January 2026", card.group())
                elif number <= 110:
                    self.assertIn("Not stated in the Gazette", card.group())
                    self.assertNotRegex(card.group(), r"\b\d{1,2}\s+(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+2026\b")
                elif number == 111:
                    self.assertIn("26 September 2026", card.group())
                else:
                    self.assertIn("28 November 2026", card.group())

    def test_bumper_llms_status_and_result_publication_wording(self) -> None:
        markup = (ROOT / "llms.txt").read_text(encoding="utf-8")
        for label in ("BR-112 Pooja", "BR-111 Thiruvonam", "BR-110 through BR-107"):
            line = next(line for line in markup.splitlines() if label in line)
            self.assertIn("Draw Completed", line)
            self.assertNotIn("unverified", line.lower())
        self.assertIn("Upcoming Draw", next(line for line in markup.splitlines() if "BR-113 Christmas" in line))
        for page in ("index.html", "faq.html"):
            with self.subTest(page=page):
                markup = (ROOT / page).read_text(encoding="utf-8")
                self.assertIn("Where can I verify official lottery results?", markup)
                self.assertNotIn("Are lottery results published by FortunaDelClub official?", markup)
                self.assertNotIn("FortunaDelClub may share publicly available result information", markup)

    def test_goa_schedule_terminology_and_recurring_draws(self) -> None:
        for page in ("index.html", "goa-lottery.html", "goa-weekly.html", "draws.html", "llms.txt"):
            markup = (ROOT / page).read_text(encoding="utf-8")
            with self.subTest(page=page):
                self.assertRegex(markup, r"(?i)5:40 PM(?: IST)?")

        weekly = (ROOT / "goa-weekly.html").read_text(encoding="utf-8")
        for day, name in (
            ("Monday", "SOM"), ("Tuesday", "MANGAL"), ("Wednesday", "BUDH"),
            ("Thursday", "GURU"), ("Friday", "SHUKRA"), ("Saturday", "SHANI"),
            ("Sunday", "RAVI"),
        ):
            with self.subTest(day=day):
                self.assertIn(f"{day}</td><td>Rajshree 10 Evening {name} Weekly", weekly)
        self.assertIn("seven individually named weekly lottery draws", weekly)
        self.assertIn("one draw scheduled every day", weekly)

        monthly = (ROOT / "goa-monthly.html").read_text(encoding="utf-8")
        self.assertIn("third Tuesday of every month at 6:30 PM IST onwards", monthly)
        self.assertIn("34,482 prizes worth ₹39,211,111", monthly)
        self.assertIn("17 February 2026", monthly)
        self.assertIn("15 December 2026 at 6:30 PM", monthly)

        for page in ("index.html", "draws.html", "llms.txt"):
            markup = (ROOT / page).read_text(encoding="utf-8")
            with self.subTest(page=page):
                self.assertRegex(markup, r"(?i)third Tuesday")
                self.assertRegex(markup, r"(?i)6:30 PM(?: IST)? onwards")
                self.assertNotRegex(markup, r"(?i)\bmonthly</.*>\bAs notified\b")

        faq = (ROOT / "faq.html").read_text(encoding="utf-8")
        self.assertIn("seven individually named weekly draws with one draw scheduled every day at 5:40 PM IST", faq)
        self.assertIn("third Tuesday of every month at 6:30 PM IST onwards", faq)

        faq_markup = faq
        json_blocks = re.findall(
            r'<script type="application/ld\+json">(.*?)</script>',
            faq_markup,
            re.DOTALL,
        )
        faq_schema = None
        for block in json_blocks:
            schema = json.loads(block)
            if schema.get("@type") == "FAQPage":
                faq_schema = schema
                break
        self.assertIsNotNone(faq_schema)
        schedule_answer = next(
            entity["acceptedAnswer"]["text"]
            for entity in faq_schema["mainEntity"]
            if entity["name"] == "How are draw schedules determined?"
        )
        for factual_text in (
            "seven individually named weekly draws",
            "one draw scheduled every day at 5:40 PM IST",
            "third Tuesday of every month at 6:30 PM IST onwards",
            "officially notified",
            "verify updates through official sources",
        ):
            with self.subTest(factual_text=factual_text):
                self.assertIn(factual_text, schedule_answer)

        for page in ("index.html", "draws.html"):
            markup = (ROOT / page).read_text(encoding="utf-8")
            with self.subTest(page=page, badge="weekly"):
                self.assertIn('<span class="badge badge-weekly">Daily</span>', markup)
                self.assertNotIn("Daily + weekly", markup)
                self.assertIn("Rajshree 10 Evening", markup)
                self.assertRegex(markup, r"5:40 PM(?: IST)?")

        index = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('class="goa-summary-table"', index)
        self.assertIn("<th scope=\"col\">Draw</th>", index)
        self.assertIn("<th scope=\"col\">Type</th>", index)
        self.assertIn("<th scope=\"col\">Time (IST)</th>", index)
        self.assertNotIn("<th scope=\"col\">Frequency</th>", index)
        self.assertIn("Rajshree 10 Evening comprises seven individually named weekly draws, with one draw scheduled each day.", index)

        draws = (ROOT / "draws.html").read_text(encoding="utf-8")
        self.assertIn('class="goa-draws-table"', draws)
        self.assertIn('data-label="Frequency"', draws)
        self.assertIn('data-label="Time"', draws)
        self.assertIn("<th scope=\"col\">Scheme</th>", draws)
        self.assertIn('data-label="Scheme"', draws)
        self.assertIn('aria-label="View Rajshree 10 Evening draw details"', draws)
        self.assertIn('aria-label="View Rajshree 300 draw details"', draws)
        self.assertIn('<th scope="col">Draw</th>', draws)
        self.assertIn('<th scope="col">Scheme</th>', draws)
        self.assertIn('<th scope="col">Time</th>', draws)
        self.assertIn('<th scope="col">Frequency</th>', draws)
        self.assertIn('<th scope="col">Details</th>', draws)

        stylesheet = (ROOT / "assets" / "style.css").read_text(encoding="utf-8")
        self.assertIn(".goa-summary-table", stylesheet)
        self.assertIn(".goa-draws-table tbody", stylesheet)
        self.assertIn(".goa-draws-table td::before", stylesheet)

    def test_kerala_mobile_schedule_summary_consistency(self) -> None:
        index = (ROOT / "index.html").read_text(encoding="utf-8")
        weekly_names = ("Bhagyathara", "SthreeSakthi", "Dhanalekshmi", "KarunyaPlus", "SuvarnaKeralam", "Karunya", "Samrudhi")
        weekly_table = re.search(r'<table class="kerala-mobile-schedule"[^>]*aria-label="Kerala Weekly Lottery Schedule">(.*?)</table>', index, re.DOTALL)
        self.assertIsNotNone(weekly_table)
        for name in weekly_names:
            visible_name = re.sub(r"<wbr>", "", weekly_table.group())
            self.assertIn(f'data-label="Draw">{name}</td>', visible_name)
        self.assertEqual(weekly_table.group().count('data-label="Time (IST)">3:00 PM'), 7)
        self.assertIn("<th scope=\"col\">Day</th>", weekly_table.group())
        self.assertIn("<th scope=\"col\">Draw</th>", weekly_table.group())
        self.assertIn("<th scope=\"col\">Time (IST)</th>", weekly_table.group())

        bumper_table = re.search(r'<table class="kerala-bumper-summary-table"[^>]*aria-label="Kerala Bumper Lottery Schedule">(.*?)</table>', index, re.DOTALL)
        self.assertIsNotNone(bumper_table)
        for number in range(107, 114):
            self.assertIn(f"BR-{number}", bumper_table.group())
        self.assertIn("Upcoming draw", bumper_table.group())
        self.assertGreaterEqual(bumper_table.group().count("Draw Completed"), 6)
        self.assertIn("Thiruvonam Bumper 2026 (Onam Bumper / Kerala Bumper)", bumper_table.group())
        self.assertIn("26 Sep 2026", bumper_table.group())
        bumper_links = {
            113: ("Christmas New Year Bumper 2026-27 — 1 Feb 2027", "kerala-bumper/br-113.html"),
            112: ("Pooja Bumper 2026 — 28 Nov 2026", "kerala-bumper/br-112.html"),
            111: ("Thiruvonam Bumper 2026 (Onam Bumper / Kerala Bumper) — 26 Sep 2026", "kerala-bumper/br-111.html"),
            110: ("Monsoon Bumper 2026 — date not stated", "kerala-bumper/br-110.html"),
            109: ("Vishu Bumper 2026 — date not stated", "kerala-bumper/br-109.html"),
            108: ("Summer Bumper 2026 — date not stated", "kerala-bumper/br-108.html"),
            107: ("XMAS New Year Bumper 2025-26 — 24 Jan 2026 (scheduled in Annexure-I)", "kerala-bumper/br-107.html"),
        }
        for number, (label, destination) in bumper_links.items():
            row = re.search(rf'<tr><td data-label="Draw">BR-{number}</td><td data-label="Bumper">(.*?)</td>', bumper_table.group())
            self.assertIsNotNone(row)
            self.assertIn(f'href="{destination}"', row.group(1))
            self.assertNotIn("aria-label=", row.group(1))
            self.assertIn(label, re.sub(r"<[^>]+>", "", row.group(1)))

        draws = (ROOT / "draws.html").read_text(encoding="utf-8")
        weekly_draws = re.search(r'<table class="kerala-mobile-schedule"[^>]*aria-label="Kerala Weekly Draws">(.*?)</table>', draws, re.DOTALL)
        self.assertIsNotNone(weekly_draws)
        for slug, name in (
            ("bhagyathara", "Bhagyathara"), ("sthree-sakthi", "SthreeSakthi"),
            ("dhanalekshmi", "Dhanalekshmi"), ("karunya-plus", "KarunyaPlus"),
            ("suvarna-keralam", "Suvarna Keralam"), ("karunya", "Karunya"),
            ("samrudhi", "Samrudhi"),
        ):
            self.assertIn(f'href="kerala-weekly/{slug}.html"', weekly_draws.group())
            self.assertIn(name, re.sub(r"<wbr>", "", weekly_draws.group()))

        bumper_draws = re.search(r'<table class="kerala-bumper-draws-table"[^>]*aria-label="Kerala Bumper Draws">(.*?)</table>', draws, re.DOTALL)
        self.assertIsNotNone(bumper_draws)
        for number in range(107, 114):
            self.assertIn(f"BR-{number}", bumper_draws.group())
        bumper_action_labels = {
            113: "View draw details for BR-113 Christmas New Year Bumper 2026-27, 1 Feb 2027",
            112: "Scheme reference for BR-112 Pooja Bumper 2026, 28 Nov 2026",
            111: "Scheme reference for BR-111 Thiruvonam Bumper 2026, 26 Sep 2026",
            110: "Scheme reference for BR-110 Monsoon Bumper 2026, no date stated in the Gazette",
            109: "Scheme reference for BR-109 Vishu Bumper 2026, no date stated in the Gazette",
            108: "Scheme reference for BR-108 Summer Bumper 2026, no date stated in the Gazette",
            107: "Scheme reference for BR-107 XMAS New Year Bumper 2025-26, 24 Jan 2026 scheduled in Annexure-I",
        }
        for number, label in bumper_action_labels.items():
            self.assertIn(f'aria-label="{label}"', bumper_draws.group())
        self.assertIn("24 Jan 2026 (scheduled in Annexure-I)", bumper_draws.group())

        weekly_overview = (ROOT / "kerala-weekly.html").read_text(encoding="utf-8")
        weekly_overview_table = re.search(r'<table class="kerala-mobile-schedule"[^>]*aria-label="Kerala Weekly Lottery Schedule">(.*?)</table>', weekly_overview, re.DOTALL)
        self.assertIsNotNone(weekly_overview_table)
        self.assertEqual(weekly_overview_table.group().count("3:00 PM"), 7)
        for slug in ("bhagyathara", "sthree-sakthi", "dhanalekshmi", "karunya-plus", "suvarna-keralam", "karunya", "samrudhi"):
            self.assertIn(f'href="kerala-weekly/{slug}.html"', weekly_overview_table.group())

        bumper_overview = (ROOT / "kerala-bumper.html").read_text(encoding="utf-8")
        annual = re.search(r'<table class="kerala-bumper-annual-table"[^>]*aria-label="Kerala Bumper Lottery Annual Schedule">(.*?)</table>', bumper_overview, re.DOTALL)
        self.assertIsNotNone(annual)
        for month, name in (
            ("January", "Christmas New Year Bumper"), ("March", "Summer Bumper"),
            ("May", "Vishu Bumper"), ("July", "Monsoon Bumper"),
            ("September", "Thiruvonam Bumper"), ("November", "Pooja Bumper"),
        ):
            self.assertIn(month, annual.group())
            self.assertIn(name, annual.group())
        self.assertEqual(annual.group().count("~2:00 PM"), 6)

        stylesheet = (ROOT / "assets" / "style.css").read_text(encoding="utf-8")
        self.assertIn(".kerala-mobile-schedule", stylesheet)
        self.assertIn(".kerala-bumper-summary-table", stylesheet)
        self.assertIn(".kerala-bumper-draws-table", stylesheet)
        self.assertIn(".kerala-bumper-annual-table", stylesheet)

    def test_owner_confirmed_business_identity_and_address(self) -> None:
        for page in ("index.html", "about.html", "llms.txt"):
            markup = (ROOT / page).read_text(encoding="utf-8")
            with self.subTest(page=page):
                self.assertIn("1,700+", markup)
                self.assertNotRegex(markup, r"1,?600\+")
                self.assertNotRegex(markup, r"(?i)(Panjim|7\+ years|over 7 years|private limited company|Legally registered PVT|PVT LTD|Fortuna Del Club)")

        for page in ("index.html", "about.html", "contact.html", "privacy-policy.html", "terms-of-use.html"):
            markup = (ROOT / page).read_text(encoding="utf-8")
            with self.subTest(page=page):
                self.assertIn("Panaji", markup)
                self.assertNotIn("Panjim", markup)

        about = (ROOT / "about.html").read_text(encoding="utf-8")
        self.assertIn("Serving since 2017", about)
        self.assertIn(
            "FortunaDelClub has been providing independent lottery assistance and information for Goa and Kerala State Lotteries since 2017, with a focus on transparency and responsible participation.",
            about,
        )
        self.assertIn("Lottery Assistance Since 2017", about)
        self.assertNotRegex(about, r"(?i)(7\+ Years|experienced since over|private limited|Legally registered|PVT LTD|Fortuna Del Club)")

        footer = (ROOT / "assets" / "includes" / "footer.html").read_text(encoding="utf-8")
        for property_name, value in (
            ("streetAddress", "St. Inez"),
            ("addressLocality", "Panaji"),
            ("addressRegion", "Goa"),
            ("postalCode", "403001"),
            ("addressCountry", "IN"),
        ):
            self.assertIn(f'"{property_name}": "{value}"', footer)
        self.assertEqual(footer.count('"@type": "Organization"'), 1)
        self.assertIn('"@id": "https://fortunadelclub.com/#organization"', footer)
        self.assertNotRegex(footer, r"(?i)(legalName|aggregateRating|reviewCount|openingHours|geo)")

        for page in ("index.html", "about.html", "contact.html"):
            markup = (ROOT / page).read_text(encoding="utf-8")
            with self.subTest(page=page, contact="whatsapp"):
                self.assertIn("https://wa.me/919645049039", markup)


if __name__ == "__main__":
    unittest.main()

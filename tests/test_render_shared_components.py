import tempfile
import unittest
from pathlib import Path
import re
from urllib.parse import urlparse, parse_qs, unquote

from tools.render_shared_components import GenerationError, render_pages, write_pages


class SharedComponentRendererTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        includes = self.root / "assets" / "includes"
        includes.mkdir(parents=True)
        (includes / "ann-bar.html").write_text(
            '<div class="announcement"><a href="index.html">Notice</a></div>\n',
            encoding="utf-8",
        )
        (includes / "header.html").write_text(
            '<header><a href="index.html"><img src="assets/logo.svg" alt="FDC"></a></header>\n',
            encoding="utf-8",
        )
        (includes / "footer.html").write_text(
            '<footer><a href="contact.html">Contact</a></footer>\n',
            encoding="utf-8",
        )
        (self.root / "index.html").write_text(self.page_markup(), encoding="utf-8")
        (self.root / "404.html").write_text(
            '<div id="fdc-header"></div>\n<main>Not found</main>\n<div id="fdc-footer"></div>\n',
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    @staticmethod
    def page_markup() -> str:
        return (
            '<div id="fdc-ann-bar"></div>\n'
            '<div id="fdc-header"></div>\n'
            '<main>Page-specific body</main>\n'
            '<div id="fdc-footer"></div>\n'
        )

    def test_renders_all_pages_and_preserves_404_exclusion(self) -> None:
        updates = render_pages(self.root)
        self.assertEqual(len(updates), 2)
        write_pages(updates)

        home = (self.root / "index.html").read_text(encoding="utf-8")
        not_found = (self.root / "404.html").read_text(encoding="utf-8")
        self.assertIn("Page-specific body", home)
        self.assertIn('<div class="announcement">', home)
        self.assertIn("FDC:ANN-BAR:START", home)
        self.assertIn("FDC:ANN-BAR:EXCLUDED", not_found)
        self.assertNotIn("class=\"announcement\"", not_found)
        self.assertIn("FDC:HEADER:START", not_found)

    def test_generation_is_idempotent_and_check_passes(self) -> None:
        write_pages(render_pages(self.root))
        self.assertEqual(render_pages(self.root), {})
        self.assertEqual(render_pages(self.root, check=True), {})

    def test_check_fails_when_generated_markers_are_missing(self) -> None:
        with self.assertRaisesRegex(GenerationError, "ANN-BAR has not been generated"):
            render_pages(self.root, check=True)

    def test_check_detects_stale_generated_markup(self) -> None:
        write_pages(render_pages(self.root))
        component_path = self.root / "assets" / "includes" / "header.html"
        component_path.write_text("<header>Updated</header>\n", encoding="utf-8")
        with self.assertRaisesRegex(GenerationError, "generated HEADER markup is stale"):
            render_pages(self.root, check=True)

    def test_duplicate_placeholders_fail_without_updates(self) -> None:
        page = self.root / "index.html"
        page.write_text(self.page_markup().replace(
            '<div id="fdc-header"></div>',
            '<div id="fdc-header"></div>\n<div id="fdc-header"></div>',
        ), encoding="utf-8")
        with self.assertRaisesRegex(GenerationError, "expected exactly one empty fdc-header"):
            render_pages(self.root)
        self.assertNotIn("FDC:HEADER:START", page.read_text(encoding="utf-8"))

    def test_malformed_and_duplicate_markers_fail(self) -> None:
        page = self.root / "index.html"
        page.write_text(
            '<!-- FDC:HEADER:START -->\n<header></header>\n'
            '<!-- FDC:HEADER:START -->\n<!-- FDC:HEADER:END -->\n'
            '<div id="fdc-ann-bar"></div><div id="fdc-footer"></div>\n',
            encoding="utf-8",
        )
        with self.assertRaisesRegex(GenerationError, "malformed or duplicate HEADER markers"):
            render_pages(self.root)

        page.write_text(
            self.page_markup().replace('<div id="fdc-footer"></div>', '<!-- FDC:NAV:START -->'),
            encoding="utf-8",
        )
        with self.assertRaisesRegex(GenerationError, "malformed FDC component marker"):
            render_pages(self.root)

    def test_future_nested_pages_get_correct_relative_paths(self) -> None:
        nested_directory = self.root / "guides" / "archive"
        nested_directory.mkdir(parents=True)
        future_page = nested_directory / "future.html"
        future_page.write_text(self.page_markup(), encoding="utf-8")

        updates = render_pages(self.root)
        nested_markup = updates[future_page]
        self.assertIn('href="../../index.html"', nested_markup)
        self.assertIn('src="../../assets/logo.svg"', nested_markup)

    def test_repository_sitemap_pages_have_page_specific_whatsapp_ctas(self) -> None:
        repository_root = Path(__file__).resolve().parents[1]
        sitemap = (repository_root / "sitemap.xml").read_text(encoding="utf-8")
        urls = re.findall(r"<loc>(.*?)</loc>", sitemap)
        self.assertEqual(len(urls), 32)

        for url in urls:
            relative = url.replace("https://fortunadelclub.com/", "")
            page = repository_root / (relative or "index.html")
            markup = page.read_text(encoding="utf-8")
            self.assertIn("FDC:WA-CTA:START", markup, relative)
            self.assertIn("FDC:WA-FLOAT:START", markup, relative)
            self.assertIn("https://wa.me/919645049039?text=", markup, relative)

    def test_public_direct_whatsapp_links_use_primary_number_and_messages(self) -> None:
        repository_root = Path(__file__).resolve().parents[1]
        direct_links = re.findall(
            r"https://wa\.me/[0-9]+(?:\?[^\"' <]+)?",
            "\n".join(
                path.read_text(encoding="utf-8")
                for path in repository_root.rglob("*.html")
                if "assets/includes" not in str(path)
            ),
        )
        self.assertTrue(direct_links)
        for href in direct_links:
            parsed = urlparse(href)
            self.assertEqual(parsed.path, "/919645049039")
            message = parse_qs(parsed.query).get("text", [""])[0]
            self.assertTrue(unquote(message).strip())
            self.assertNotIn("Connect-from-", unquote(message))

    def test_community_invites_remain_unchanged(self) -> None:
        repository_root = Path(__file__).resolve().parents[1]
        html = "\n".join(
            path.read_text(encoding="utf-8")
            for path in repository_root.rglob("*.html")
            if "assets/includes" not in str(path)
        )
        self.assertIn("https://chat.whatsapp.com/DDS7bXsxUv1AtjZvQZHo9n", html)
        self.assertIn("https://chat.whatsapp.com/EHgfdK3zp9I6CEoK3fjj3q", html)

    def test_shared_whatsapp_cta_source_is_placed_after_the_hero(self) -> None:
        repository_root = Path(__file__).resolve().parents[1]
        for page_name in ("index.html", "kerala-bumper.html", "kerala-weekly.html", "goa-lottery.html"):
            markup = (repository_root / page_name).read_text(encoding="utf-8")
            first_section_end = markup.find("</section>")
            cta_marker = markup.find("FDC:WA-CTA:START")
            self.assertNotEqual(first_section_end, -1)
            self.assertGreater(cta_marker, first_section_end)


if __name__ == "__main__":
    unittest.main()

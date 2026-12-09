#!/usr/bin/env python3
"""Render shared HTML fragments into static page source."""

from __future__ import annotations

import argparse
import os
import re
import stat
import sys
import tempfile
from pathlib import Path
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
COMPONENTS = (
    ("ANN-BAR", "assets/includes/ann-bar.html", "fdc-ann-bar"),
    ("HEADER", "assets/includes/header.html", "fdc-header"),
    ("FOOTER", "assets/includes/footer.html", "fdc-footer"),
)
ANN_BAR_EXCLUDED = "<!-- FDC:ANN-BAR:EXCLUDED -->"
WA_PRIMARY_NUMBER = "919645049039"
WA_CTA_MARKER_START = "<!-- FDC:WA-CTA:START -->"
WA_CTA_MARKER_END = "<!-- FDC:WA-CTA:END -->"
WA_FLOAT_MARKER_START = "<!-- FDC:WA-FLOAT:START -->"
WA_FLOAT_MARKER_END = "<!-- FDC:WA-FLOAT:END -->"
MARKER_PREFIX = re.compile(r"<!--\s*FDC:", re.IGNORECASE)
LOCAL_ATTRIBUTE = re.compile(
    r"""(?P<attribute>\b(?:href|src)\s*=\s*)(?P<quote>["'])(?P<url>[^"']+)(?P=quote)""",
    re.IGNORECASE,
)

WHATSAPP_PAGES = {
    "index.html": ("Get More Information", "Hi FDC, I'd like to know more about your Lottery Assistance Service.", "general", "home"),
    "goa-lottery.html": ("Get Goa Details", "Hi FDC, I'd like to know more about Goa State Lottery assistance.", "goa", "hub"),
    "kerala-lottery.html": ("Get Kerala Details", "Hi FDC, I'd like to know more about Kerala State Lottery assistance.", "kerala", "hub"),
    "draws.html": ("Get Draw Details", "Hi FDC, I'd like more information about the lottery draw schedules.", "general", "schedules"),
    "faq.html": ("Get Further Clarification", "Hi FDC, I'd like further clarification about your Lottery Assistance Service.", "general", "faq"),
    "about.html": ("Explore FDC Services", "Hi FDC, I'd like to know more about FortunaDelClub and its assistance services.", "general", "about"),
    "contact.html": ("Get in Touch", "Hi FDC, I'd like to contact FortunaDelClub about Lottery Assistance Service.", "general", "contact"),
    "fdc-updates.html": ("Get Update Information", "Hi FDC, I'd like more information about current lottery updates and FDC services.", "general", "updates"),
    "goa-weekly.html": ("Get Goa Details", "Hi FDC, I'd like more information about Goa Rajshree 10.", "goa", "rajshree10"),
    "goa-monthly.html": ("Get Goa Details", "Hi FDC, I'd like more information about Goa Rajshree 300.", "goa", "rajshree300"),
    "goa-ticket-format.html": ("Get Ticket Clarification", "Hi FDC, I'd like help understanding the Goa lottery ticket format.", "goa", "ticket-format"),
    "kerala-weekly.html": ("Explore Weekly Lotteries", "Hi FDC, I'd like more information about Kerala weekly lotteries.", "kerala", "weekly-hub"),
    "kerala-weekly/bhagyathara.html": ("Get Draw Details", "Hi FDC, I'd like more information about Bhagyathara weekly lottery.", "kerala", "bhagyathara"),
    "kerala-weekly/sthree-sakthi.html": ("Get Draw Details", "Hi FDC, I'd like more information about SthreeSakthi weekly lottery.", "kerala", "sthree-sakthi"),
    "kerala-weekly/dhanalekshmi.html": ("Get Draw Details", "Hi FDC, I'd like more information about Dhanalekshmi weekly lottery.", "kerala", "dhanalekshmi"),
    "kerala-weekly/karunya-plus.html": ("Get Draw Details", "Hi FDC, I'd like more information about Karunya Plus weekly lottery.", "kerala", "karunya-plus"),
    "kerala-weekly/suvarna-keralam.html": ("Get Draw Details", "Hi FDC, I'd like more information about Suvarna Keralam weekly lottery.", "kerala", "suvarna-keralam"),
    "kerala-weekly/karunya.html": ("Get Draw Details", "Hi FDC, I'd like more information about Karunya weekly lottery.", "kerala", "karunya"),
    "kerala-weekly/samrudhi.html": ("Get Draw Details", "Hi FDC, I'd like more information about Samrudhi weekly lottery.", "kerala", "samrudhi"),
    "kerala-bumper.html": ("Explore Bumper Lotteries", "Hi FDC, I'd like more information about Kerala bumper lotteries.", "kerala", "bumper-hub"),
    "kerala-bumper/br-113.html": ("Get Bumper Details", "Hi FDC, I'd like more information about Christmas New Year Bumper 2026–27 (BR113).", "kerala", "br113"),
    "kerala-bumper/br-112.html": ("Get Result Information", "Hi FDC, I'd like information about Pooja Bumper 2026 (BR112) results.", "kerala", "br112"),
    "kerala-bumper/br-111.html": ("Get Draw Details", "Hi FDC, I'd like more information about Thiruvonam Bumper 2026 (BR111).", "kerala", "br111"),
    "kerala-bumper/br-110.html": ("Get Draw Details", "Hi FDC, I'd like more information about Monsoon Bumper 2026 (BR110).", "kerala", "br110"),
    "kerala-bumper/br-109.html": ("Get Draw Details", "Hi FDC, I'd like more information about Vishu Bumper 2026 (BR109).", "kerala", "br109"),
    "kerala-bumper/br-108.html": ("Get Draw Details", "Hi FDC, I'd like more information about Summer Bumper 2026 (BR108).", "kerala", "br108"),
    "kerala-bumper/br-107.html": ("Get Draw Details", "Hi FDC, I'd like more information about Christmas New Year Bumper 2025–26 (BR107).", "kerala", "br107"),
    "kerala-ticket-format.html": ("Get Format Clarification", "Hi FDC, I'd like to understand the Kerala lottery ticket number format.", "kerala", "ticket-format"),
    "kerala-gallery.html": ("Get Kerala Details", "Hi FDC, I'd like more information about Kerala lottery assistance and FDC services.", "kerala", "gallery"),
    "privacy-policy.html": ("Get Policy Clarification", "Hi FDC, I'd like clarification about your privacy practices.", "general", "privacy"),
    "terms-of-use.html": ("Get Terms Clarification", "Hi FDC, I'd like clarification about your terms of use.", "general", "terms"),
    "responsible-participation.html": ("Get Responsible Participation Clarification", "Hi FDC, I'd like further clarification about responsible participation.", "general", "responsible-participation"),
}

# Pages with an equivalent hero button keep it and place the shared CTA after
# the next content section, rather than repeating the same enquiry immediately.
WA_AFTER_SECOND_SECTION = {
    "index.html": "after-services",
    "goa-weekly.html": "after-draw-details",
    "goa-monthly.html": "after-draw-details",
}
WA_AFTER_HERO = {
    "goa-lottery.html", "kerala-lottery.html", "draws.html",
    "goa-ticket-format.html", "kerala-ticket-format.html",
    "kerala-weekly.html", "kerala-bumper.html",
    *(key for key in WHATSAPP_PAGES if key.startswith(("kerala-weekly/", "kerala-bumper/"))),
}


class GenerationError(Exception):
    """Raised when page markers or component generation are unsafe."""


def read_text(path: Path) -> str:
    with path.open("r", encoding="utf-8", newline="") as source:
        return source.read()


def marker(key: str, position: str) -> str:
    return f"<!-- FDC:{key}:{position} -->"


def component_markers(key: str) -> tuple[str, str]:
    return marker(key, "START"), marker(key, "END")


def validate_marker_syntax(page: Path, text: str) -> None:
    known = {
        ANN_BAR_EXCLUDED,
        WA_CTA_MARKER_START,
        WA_CTA_MARKER_END,
        WA_FLOAT_MARKER_START,
        WA_FLOAT_MARKER_END,
        *(marker(key, position) for key, _, _ in COMPONENTS for position in ("START", "END")),
    }
    for match in MARKER_PREFIX.finditer(text):
        comment_end = text.find("-->", match.start())
        if comment_end == -1:
            raise GenerationError(f"{page}: unterminated FDC component marker")
        comment = text[match.start() : comment_end + 3]
        if comment not in known:
            raise GenerationError(f"{page}: malformed FDC component marker: {comment}")


def placeholder_pattern(element_id: str) -> re.Pattern[str]:
    return re.compile(
        rf"""<div\b(?=[^>]*\bid\s*=\s*["']{re.escape(element_id)}["'])[^>]*>\s*</div>""",
        re.IGNORECASE | re.DOTALL,
    )


def id_pattern(element_id: str) -> re.Pattern[str]:
    return re.compile(
        rf"""\bid\s*=\s*(["']){re.escape(element_id)}\1""",
        re.IGNORECASE,
    )


def rewrite_relative_urls(markup: str, relative_page: Path) -> str:
    depth = len(relative_page.parts) - 1
    if depth <= 0:
        return markup
    prefix = "../" * depth

    def replace(match: re.Match[str]) -> str:
        url = match.group("url")
        if url.startswith(("/", "#")) or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", url):
            return match.group(0)
        return f'{match.group("attribute")}{match.group("quote")}{prefix}{url}{match.group("quote")}'

    return LOCAL_ATTRIBUTE.sub(replace, markup)


def rendered_block(key: str, source: str, relative_page: Path) -> str:
    markup = source.replace("\r\n", "\n").replace("\r", "\n").rstrip("\n")
    markup = rewrite_relative_urls(markup, relative_page)
    start, end = component_markers(key)
    return f"{start}\n{markup}\n{end}"


def render_component(
    page: Path,
    text: str,
    key: str,
    element_id: str,
    source: str,
    relative_page: Path,
    check: bool,
) -> str:
    start, end = component_markers(key)
    start_count, end_count = text.count(start), text.count(end)
    placeholder = placeholder_pattern(element_id)
    placeholder_matches = list(placeholder.finditer(text))
    id_count = len(id_pattern(element_id).findall(text))

    if start_count == 0 and end_count == 0:
        if check:
            raise GenerationError(f"{page}: {key} has not been generated; run the renderer")
        if id_count != 1 or len(placeholder_matches) != 1:
            raise GenerationError(
                f"{page}: expected exactly one empty {element_id} placeholder; "
                f"found {id_count} matching id(s) and {len(placeholder_matches)} valid placeholder(s)"
            )
        block = rendered_block(key, source, relative_page)
        match = placeholder_matches[0]
        return text[: match.start()] + block + text[match.end() :]

    if start_count != 1 or end_count != 1:
        raise GenerationError(
            f"{page}: malformed or duplicate {key} markers "
            f"(start={start_count}, end={end_count})"
        )
    if id_count or placeholder_matches:
        raise GenerationError(f"{page}: {key} marker block duplicates its {element_id} placeholder")

    start_at, end_at = text.index(start), text.index(end)
    if end_at < start_at:
        raise GenerationError(f"{page}: {key} end marker appears before its start marker")

    end_after = end_at + len(end)
    expected = rendered_block(key, source, relative_page)
    current = text[start_at:end_after]
    if check:
        if current != expected:
            raise GenerationError(f"{page}: generated {key} markup is stale; run the renderer")
        return text
    return text[:start_at] + expected + text[end_after:]


def whatsapp_markup(template: str, page_config: tuple[str, str, str, str], position: str) -> str:
    label, message, lottery_type, draw_type = page_config
    encoded_message = quote(message, safe="")
    return (
        template.replace("{{WA_LABEL}}", label)
        .replace("{{WA_MESSAGE}}", encoded_message)
        .replace("{{LOTTERY_TYPE}}", lottery_type)
        .replace("{{DRAW_TYPE}}", draw_type)
        .replace("{{CTA_POSITION}}", position)
    )


def section_end_after_header(page: Path, text: str, section_number: int) -> int:
    header_end = text.find(marker("HEADER", "END"))
    if header_end == -1:
        raise GenerationError(f"{page}: cannot locate header for WhatsApp CTA placement")
    depth = 0
    for match in re.finditer(r"<section\b[^>]*>|</section\s*>", text[header_end:], re.IGNORECASE):
        if match.group().lower().startswith("</"):
            depth -= 1
            if depth < 0:
                break
            if depth == 0:
                section_number -= 1
                if section_number == 0:
                    return header_end + match.end()
        else:
            depth += 1
    raise GenerationError(f"{page}: cannot locate the target section for WhatsApp CTA placement")


def render_whatsapp_components(
    page: Path,
    text: str,
    cta_template: str | None,
    float_template: str | None,
    relative_page: Path,
    check: bool,
) -> str:
    if relative_page.as_posix() == "404.html":
        for marker in (WA_CTA_MARKER_START, WA_CTA_MARKER_END, WA_FLOAT_MARKER_START, WA_FLOAT_MARKER_END):
            if marker in text:
                raise GenerationError(f"{page}: 404 WhatsApp component conflicts with the 404 exclusion")
        return text

    if cta_template is None or float_template is None:
        return text

    page_key = relative_page.as_posix()
    if page_key not in WHATSAPP_PAGES:
        raise GenerationError(f"{page}: missing WhatsApp page configuration")
    position = WA_AFTER_SECOND_SECTION.get(page_key, "after-hero" if page_key in WA_AFTER_HERO else "closing")
    cta_markup = whatsapp_markup(cta_template, WHATSAPP_PAGES[page_key], position)
    float_markup = whatsapp_markup(float_template, WHATSAPP_PAGES[page_key], position)

    cta_expected = f"{WA_CTA_MARKER_START}\n{cta_markup.strip()}\n{WA_CTA_MARKER_END}"
    float_expected = f"{WA_FLOAT_MARKER_START}\n{float_markup.strip()}\n{WA_FLOAT_MARKER_END}"

    cta_counts = (text.count(WA_CTA_MARKER_START), text.count(WA_CTA_MARKER_END))
    float_counts = (text.count(WA_FLOAT_MARKER_START), text.count(WA_FLOAT_MARKER_END))
    if cta_counts == (0, 0) and float_counts == (0, 0):
        if check:
            raise GenerationError(f"{page}: WhatsApp components have not been generated; run the renderer")
        main_end = text.rfind("</main>")
        body_end = text.rfind("</body>")
        if body_end == -1:
            raise GenerationError(f"{page}: cannot place the WhatsApp components")
        if page_key in WA_AFTER_HERO or page_key in WA_AFTER_SECOND_SECTION:
            insertion = section_end_after_header(page, text, 2 if page_key in WA_AFTER_SECOND_SECTION else 1)
            text = text[:insertion] + "\n" + cta_expected + "\n" + text[insertion:]
        elif main_end != -1:
            text = text[:main_end] + cta_expected + "\n" + text[main_end:]
        else:
            text = text[:body_end] + cta_expected + "\n" + text[body_end:]
        body_end = text.rfind("</body>")
        return text[:body_end] + float_expected + "\n" + text[body_end:]

    if cta_counts != (1, 1) or float_counts != (1, 1):
        raise GenerationError(
            f"{page}: malformed or duplicate WhatsApp markers "
            f"(cta={cta_counts}, float={float_counts})"
        )

    cta_start = text.index(WA_CTA_MARKER_START)
    cta_end = text.index(WA_CTA_MARKER_END)
    if cta_end < cta_start:
        raise GenerationError(f"{page}: WhatsApp CTA end marker appears before its start marker")
    cta_end_after = cta_end + len(WA_CTA_MARKER_END)
    current_cta = text[cta_start:cta_end_after]
    if check and current_cta != cta_expected:
        raise GenerationError(f"{page}: generated WhatsApp CTA markup is stale; run the renderer")
    if page_key in WA_AFTER_HERO or page_key in WA_AFTER_SECOND_SECTION:
        without_cta = text[:cta_start] + text[cta_end_after:]
        insertion = section_end_after_header(page, without_cta, 2 if page_key in WA_AFTER_SECOND_SECTION else 1)
        if cta_start < insertion or without_cta[insertion:cta_start].strip():
            if check:
                raise GenerationError(f"{page}: WhatsApp CTA is not immediately after its target section")
            text = without_cta[:insertion] + "\n" + cta_expected + "\n" + without_cta[insertion:]
        else:
            text = text[:cta_start] + cta_expected + text[cta_end_after:]
    else:
        text = text[:cta_start] + cta_expected + text[cta_end_after:]

    float_start = text.index(WA_FLOAT_MARKER_START)
    float_end = text.index(WA_FLOAT_MARKER_END)
    if float_end < float_start:
        raise GenerationError(f"{page}: floating WhatsApp end marker appears before its start marker")
    float_end_after = float_end + len(WA_FLOAT_MARKER_END)
    current_float = text[float_start:float_end_after]
    if check and current_float != float_expected:
        raise GenerationError(f"{page}: generated floating WhatsApp markup is stale; run the renderer")
    return text[:float_start] + float_expected + text[float_end_after:]


def render_page(
    page: Path,
    text: str,
    sources: dict[str, str],
    check: bool = False,
    relative_page: Path | None = None,
) -> str:
    relative_page = relative_page or Path(page.name)
    validate_marker_syntax(page, text)
    is_404 = relative_page.as_posix() == "404.html"

    exclusion_count = text.count(ANN_BAR_EXCLUDED)
    if is_404:
        ann_id_count = len(id_pattern("fdc-ann-bar").findall(text))
        ann_start, ann_end = component_markers("ANN-BAR")
        if exclusion_count > 1 or ann_id_count or ann_start in text or ann_end in text:
            raise GenerationError(f"{page}: 404 announcement-bar exclusion is duplicated or conflicts with markup")
        if check and exclusion_count != 1:
            raise GenerationError(f"{page}: missing {ANN_BAR_EXCLUDED} marker")
    elif exclusion_count:
        raise GenerationError(f"{page}: announcement-bar exclusion is only valid on 404.html")

    result = text
    for key, _, element_id in COMPONENTS:
        if is_404 and key == "ANN-BAR":
            continue
        result = render_component(
            page,
            result,
            key,
            element_id,
            sources[key],
            relative_page,
            check,
        )

    if is_404 and not exclusion_count:
        header_start, _ = component_markers("HEADER")
        header_at = result.find(header_start)
        if header_at == -1:
            raise GenerationError(f"{page}: cannot place the 404 announcement-bar exclusion marker")
        result = result[:header_at] + ANN_BAR_EXCLUDED + "\n" + result[header_at:]

    cta_template = sources.get("WA-CTA")
    float_template = sources.get("WA-FLOAT")
    return render_whatsapp_components(
        page,
        result,
        cta_template,
        float_template,
        relative_page,
        check,
    )


def render_pages(root: Path, check: bool = False) -> dict[Path, str]:
    sources: dict[str, str] = {}
    for key, source_path, _ in COMPONENTS:
        path = root / source_path
        content = read_text(path)
        if not content.strip():
            raise GenerationError(f"{path}: component source is empty")
        validate_marker_syntax(path, content)
        sources[key] = content

    cta_source = root / "assets/includes/whatsapp-page-cta.html"
    float_source = root / "assets/includes/whatsapp-floating.html"
    if cta_source.exists() and float_source.exists():
        sources["WA-CTA"] = read_text(cta_source)
        sources["WA-FLOAT"] = read_text(float_source)

    pages = site_pages(root)
    if not pages:
        raise GenerationError(f"{root}: no HTML pages found")
    if root / "index.html" not in pages or root / "404.html" not in pages:
        raise GenerationError(f"{root}: expected index.html and 404.html in the site root")

    updates: dict[Path, str] = {}
    errors: list[str] = []
    for page in pages:
        original = read_text(page)
        try:
            rendered = render_page(
                page,
                original,
                sources,
                check=check,
                relative_page=page.relative_to(root),
            )
        except GenerationError as error:
            errors.append(str(error))
            continue
        if check and rendered != original:
            errors.append(f"{page}: generated markup is stale; run the renderer")
        elif rendered != original:
            updates[page] = rendered

    if errors:
        raise GenerationError("\n".join(errors))
    return updates


def site_pages(root: Path) -> list[Path]:
    return sorted(
        path
        for path in root.rglob("*.html")
        if path.relative_to(root).parts[:2] != ("assets", "includes")
    )


def write_pages(updates: dict[Path, str]) -> None:
    staged: list[tuple[Path, Path]] = []
    try:
        for destination, content in updates.items():
            file_descriptor, temporary_name = tempfile.mkstemp(
                prefix=f".{destination.name}.",
                suffix=".tmp",
                dir=destination.parent,
                text=True,
            )
            temporary = Path(temporary_name)
            staged.append((temporary, destination))
            mode = stat.S_IMODE(destination.stat().st_mode)
            os.chmod(temporary, mode)
            with os.fdopen(file_descriptor, "w", encoding="utf-8", newline="") as output:
                output.write(content)

        for temporary, destination in staged:
            os.replace(temporary, destination)
    finally:
        for temporary, _ in staged:
            if temporary.exists():
                temporary.unlink()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if any page is not generated or differs from the component sources",
    )
    args = parser.parse_args()

    try:
        updates = render_pages(ROOT, check=args.check)
        if args.check:
            print(f"Checked {len(site_pages(ROOT))} site page(s); generated components are current.")
        elif updates:
            write_pages(updates)
            print(f"Rendered shared components into {len(updates)} HTML page(s).")
        else:
            print("Shared component markup is already current.")
    except (GenerationError, OSError, UnicodeError) as error:
        print(f"render_shared_components: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

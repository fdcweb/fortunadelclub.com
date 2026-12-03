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


ROOT = Path(__file__).resolve().parents[1]
COMPONENTS = (
    ("ANN-BAR", "assets/includes/ann-bar.html", "fdc-ann-bar"),
    ("HEADER", "assets/includes/header.html", "fdc-header"),
    ("FOOTER", "assets/includes/footer.html", "fdc-footer"),
)
ANN_BAR_EXCLUDED = "<!-- FDC:ANN-BAR:EXCLUDED -->"
MARKER_PREFIX = re.compile(r"<!--\s*FDC:", re.IGNORECASE)
LOCAL_ATTRIBUTE = re.compile(
    r"""(?P<attribute>\b(?:href|src)\s*=\s*)(?P<quote>["'])(?P<url>[^"']+)(?P=quote)""",
    re.IGNORECASE,
)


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

    return result


def render_pages(root: Path, check: bool = False) -> dict[Path, str]:
    sources: dict[str, str] = {}
    for key, source_path, _ in COMPONENTS:
        path = root / source_path
        content = read_text(path)
        if not content.strip():
            raise GenerationError(f"{path}: component source is empty")
        validate_marker_syntax(path, content)
        sources[key] = content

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

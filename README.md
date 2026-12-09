# FortunaDelClub

FortunaDelClub is a static HTML website hosted through the existing GitHub Pages and Cloudflare arrangement. `PROJECT_CONTEXT.md` is the authoritative development policy.

## Shared page components

The announcement bar, header, and footer source markup is maintained in:

- `assets/includes/ann-bar.html`
- `assets/includes/header.html`
- `assets/includes/footer.html`

`tools/render_shared_components.py` inserts these components into the site HTML with explicit FDC start/end markers. The generated HTML is committed with the site pages; `assets/main.js` handles interactions and does not fetch shared fragments. The 404 page intentionally excludes the announcement bar. `assets/includes/disclaimer.html` is not processed by this tool.

Run the dependency-free Python 3 generator from the repository root:

```sh
python3 tools/render_shared_components.py
python3 tools/render_shared_components.py --check
```

The check exits unsuccessfully if generated markup is missing, malformed, or out of date. The generator validates all site pages before staging replacements. Future pages can use the `fdc-ann-bar`, `fdc-header`, and `fdc-footer` empty `<div>` placeholders; nested pages have relative component links adjusted automatically.

The WhatsApp component configuration in the renderer also defines placement: search pages use the section immediately after the hero, while pages with an equivalent hero button place the shared CTA after the next content section. The check verifies those positions as well as the generated markup.

## Mandatory pre-deployment procedure

1. Update the relevant shared source component.
2. Run the generation script.
3. Run the generation check.
4. Review the generated page changes.
5. Complete the compliance and technical checklist in `PROJECT_CONTEXT.md`.
6. Obtain approval where required.
7. Publish through the existing deployment method. Do not add a workflow, change hosting settings, or deploy before approval.

## Rollback

Treat a shared-component architecture rollback as one coherent change: restore the pre-rendered page HTML, `assets/main.js`, and `assets/style.css` together with the corresponding generator and documentation changes. After an approved deployment, revert the complete change set rather than partially restoring the runtime loader. No cache settings are changed by the generator; if stale HTML remains after publication, allow the existing cache to expire or request an approved cache purge.

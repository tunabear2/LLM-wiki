"""Show each linked note's update date on the Paper Notes index."""

from datetime import date
import logging
import re


log = logging.getLogger("mkdocs.hooks.paper_dates")
# Markdown renders both tight and loose lists. Only the first link is the title.
TITLE_LINK = re.compile(r'<li>\s*(?:<p>)?<a href="([^"]+)"[^>]*>.*?</a>')


def on_page_context(context, *, page, **kwargs):
    if page.file.src_uri != "papers/index.md":
        return context

    # All notes have been parsed by this stage, including those outside the nav.
    notes = {file.url_relative_to(page.file): file.page for file in context["pages"]}
    dates = []

    def add_date(match):
        note = notes.get(match[1])
        if not note:
            return match[0]
        try:
            updated = date.fromisoformat(str(note.meta.get("updated"))).isoformat()
        except ValueError:
            log.warning("Missing or invalid 'updated' date in %s", note.file.src_uri)
            return match[0]
        dates.append(updated)
        return (
            f'{match[0]} <time class="kb-paper-date" datetime="{updated}" '
            f'title="노트 업데이트" aria-label="노트 업데이트 {updated}">{updated}</time>'
        )

    page.content = TITLE_LINK.sub(add_date, page.content)
    if dates:
        latest = context["latest_paper_update"] = max(dates)
        page.content = re.sub(
            r"(<h1\b[^>]*>[^<]*)",
            rf'\1 <time class="kb-paper-date" datetime="{latest}">최근 업데이트 {latest}</time>',
            page.content,
            count=1,
        )
    return context

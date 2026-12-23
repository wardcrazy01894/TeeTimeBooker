"""The link-preview card (X, iMessage, Slack, Discord) for a posted link to the site.

X draws no card at all for a page without an image (operator, 2026-12-23: links to two sibling
sites went out bare for that reason). A crawler asking for ``/`` is redirected to the sign-in
page, so that page carries the tags, and the image is a static file anyone may fetch.
"""

from __future__ import annotations

import re
import struct

import httpx

from tests.web.conftest import BASE_URL

_META = re.compile(r"<meta\b[^>]*>")


def _meta(html: str, attr: str, key: str) -> str:
    """The content of the one ``<meta {attr}="{key}">``. Open Graph keys are ``property=``, X's
    own are ``name=``: some readers take only that spelling."""
    live = re.sub(r"<!--.*?-->", "", html, flags=re.DOTALL)
    tags = [t for t in _META.findall(live) if f' {attr}="{key}"' in t]
    assert len(tags) == 1, f'<meta {attr}="{key}"> must appear exactly once, found {len(tags)}'
    content = re.search(r'\scontent="([^"]*)"', tags[0])
    assert content is not None, f"{key} has no content"
    return content.group(1)


async def test_a_crawler_asking_for_the_site_lands_on_the_page_with_the_card(
    client: httpx.AsyncClient,
) -> None:
    landing = await client.get("/", follow_redirects=True)
    assert landing.status_code == 200
    assert landing.url.path == "/login"
    assert _meta(landing.text, "name", "twitter:card") == "summary_large_image"


async def test_sign_in_page_names_the_card_image_by_absolute_url_on_the_public_origin(
    client: httpx.AsyncClient,
) -> None:
    html = (await client.get("/login")).text
    image = _meta(html, "property", "og:image")
    assert re.fullmatch(re.escape(BASE_URL) + r"/static/og-image\.png\?v=[0-9a-f]{12}", image)
    assert _meta(html, "name", "twitter:image") == image
    assert _meta(html, "property", "og:url") == f"{BASE_URL}/"
    assert _meta(html, "property", "og:image:width") == "1200"
    assert _meta(html, "property", "og:image:height") == "630"
    for attr, key in (
        ("property", "og:title"),
        ("property", "og:description"),
        ("property", "og:image:alt"),
        ("name", "twitter:title"),
        ("name", "twitter:description"),
    ):
        assert len(_meta(html, attr, key)) > 10, key


async def test_the_card_image_is_served_without_a_session_as_a_1200x630_png(
    client: httpx.AsyncClient,
) -> None:
    html = (await client.get("/login")).text
    path = _meta(html, "property", "og:image").removeprefix(BASE_URL)
    image = await client.get(path)
    assert image.status_code == 200
    assert image.headers["content-type"] == "image/png"
    body = image.content
    assert body[:8] == b"\x89PNG\r\n\x1a\n"
    assert struct.unpack(">II", body[16:24]) == (1200, 630)
    assert len(body) < 1_000_000


async def test_signed_out_pages_other_than_sign_in_do_not_repeat_the_card(
    client: httpx.AsyncClient,
) -> None:
    # One home for the tags: the base template must not grow a second copy.
    missing = await client.get("/no-such-page")
    assert "og:image" not in missing.text

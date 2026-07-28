from pathlib import Path
from typing import Final

import fstache
from django.http import HttpRequest, HttpResponse, StreamingHttpResponse
from django.urls import URLPattern, path

_TEMPLATES_DIR: Final = Path(__file__).parent / "templates"

render = fstache.create_dev_renderer(_TEMPLATES_DIR, remove_extension=True)


def _home_data() -> dict[str, object]:
    return {
        "title": "Fstache + Django",
        "heading": "Server-rendered Mustache",
        "lead": "A small Django app using one filesystem Fstache renderer.",
        "notice": "<strong>This variable is escaped.</strong>",
        "safe_badge_html": '<span class="badge">trusted HTML</span>',
        "nav_items": [
            {"href": "/", "label": "Home"},
            {"href": "/stream", "label": "Stream"},
        ],
        "cards": [
            {
                "title": "One renderer",
                "body": "Create the renderer once at module load and reuse it.",
            },
            {
                "title": "HTML bytes",
                "body": "Return rendered bytes directly from HttpResponse.",
            },
            {
                "title": "Streaming",
                "body": "Pass render chunks to StreamingHttpResponse.",
            },
        ],
        "features": [
            "Escaped variables",
            "Unescaped trusted HTML",
            "Sections and partial templates",
        ],
    }


def homepage(_request: HttpRequest) -> HttpResponse:
    page = render("pages/home", _home_data())

    return HttpResponse(page.to_bytes(), content_type="text/html")


def stream_homepage(_request: HttpRequest) -> StreamingHttpResponse:
    page = render("pages/home", _home_data())

    return StreamingHttpResponse(
        page.iter_chunks(),
        content_type="text/html",
    )


urlpatterns: Final[list[URLPattern]] = [
    path("", homepage),
    path("stream", stream_homepage),
]

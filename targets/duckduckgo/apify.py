"""DuckDuckGo (US) - Apify.

Actor: epctex~duckduckgo-scraper

"""

import sys
from pathlib import Path
from urllib.parse import parse_qs, urlparse

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  

ACTOR = "epctex~duckduckgo-scraper"
ENDPOINT = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"


def _query(url, param="q"):
    """The input list holds search URLs; this Actor wants the term itself."""
    return parse_qs(urlparse(url).query)[param][0]


def build_request(url):

    return {
        "method": "POST",
        "url": ENDPOINT,
        "params": {"timeout": 120, "memory": 1024},
        "json": {
            "search": _query(url),
            "searchMode": "default",
            "region": "us-en",
            "safeSearch": "OFF",
            "maxItems": 20,
            "endPage": 1,
            "proxy": {"useApifyProxy": True},
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=1_500,
    )

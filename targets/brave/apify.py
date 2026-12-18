"""Brave Search (US) - Apify.

Actor: thescrappa~brave-search-scraper 
"""

import sys
from pathlib import Path
from urllib.parse import parse_qs, urlparse

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  

ACTOR = "thescrappa~brave-search-scraper"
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
            "queries": [{"query": _query(url), "language": "english"}],
            "page": 1,
            "maxResults": 1,
            "include_html": False,
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,

        require_json=["title", "link"],
    )

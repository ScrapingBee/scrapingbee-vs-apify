"""Bing Search (US) - Apify.

Actor: tri_angle~bing-search-scraper

"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  

ACTOR = "tri_angle~bing-search-scraper"
ENDPOINT = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"


def build_request(url):
    return {
        "method": "POST",
        "url": ENDPOINT,
        "params": {"timeout": 120, "memory": 1024},
        "json": {
            "queries": url,
            "maxPagesPerQuery": 1,
            "marketCode": "en-US",
            "saveHtml": False,
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=2_000,
    )

"""Bol.com (NL) - Apify.

Actor: muhammetakkurtt~bol-com-scraper  (113k runs)
The only well-used bol.com Actor. It is keyed on product id, not URL.

Input: productIds — the id is pulled out of each URL, the way the ScrapingBee
Amazon and Walmart scripts pull theirs.
"""

import re
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  # noqa: E402

ACTOR = "muhammetakkurtt~bol-com-scraper"
ENDPOINT = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"


def build_request(url):
    """Bol product ids are the long number at the end of the URL."""
    return {
        "method": "POST",
        "url": ENDPOINT,
        "params": {"timeout": 120, "memory": 1024},
        "json": {
            "productIds": [re.search(r"/(\d{6,})/?$", url).group(1)],
            "country": "nl",
            "language": "nl",
            "includeOffers": False,
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=800,
    )

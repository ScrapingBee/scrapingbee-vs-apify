"""Airbnb - Apify.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  

ACTOR = "curious_coder~airbnb-scraper"
ENDPOINT = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"


def build_request(url):
    
    return {
        "method": "POST",
        "url": ENDPOINT,
        "params": {"timeout": 180, "memory": 2048},
        "json": {
            "urls": [url],
            "scrapeDetail": True,
            "scrapeReviews": True,
            "scrapeAvailability": False,
            "count": 10,
            "limitPerUrl": 1,
            "currency": "USD",
            "proxy": {"useApifyProxy": True},
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=1_500,
    )

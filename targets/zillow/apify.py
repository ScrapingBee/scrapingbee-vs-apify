"""Zillow - Apify.

Actor: maxcopell~zillow-detail-scraper 
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  

ACTOR = "maxcopell~zillow-detail-scraper"
ENDPOINT = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"


def build_request(url):

    return {
        "method": "POST",
        "url": ENDPOINT,
        "params": {"timeout": 120, "memory": 2048},
        "json": {
            "startUrls": [{"url": url}],
            "propertyStatus": "FOR_SALE",
            "extractBuildingUnits": "disabled",
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=1_500,
    )

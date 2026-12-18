"""Uber Eats - Apify.

Actor: borderline~uber-eats-scraper-ppr  

"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  

ACTOR = "borderline~uber-eats-scraper-ppr"
ENDPOINT = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"


def build_request(url):
    
    return {
        "method": "POST",
        "url": ENDPOINT,
        "params": {"timeout": 120, "memory": 2048},
        "json": {
            "urls": [url],
            "locale": "en-US",
            "addressCountry": "US",
            "diningMode": "DELIVERY",
            "maxRows": 1,
            "getMenuCustomizations": False,
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=2_000,
    )

"""Best Buy - Apify.

Actor: benthepythondev~bestbuy-scraper

"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run 

ACTOR = "benthepythondev~bestbuy-scraper"
ENDPOINT = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"


def build_request(url):
    """One Actor run per URL, answered with its dataset."""
    return {
        "method": "POST",
        "url": ENDPOINT,
        "params": {"timeout": 120, "memory": 1024},
        "json": {
            "mode": "direct_urls",
            "productUrls": [url],
            "maxProducts": 1,
            "includeSpecifications": False,
            "proxyConfiguration": {"useApifyProxy": True, "apifyProxyGroups": ["RESIDENTIAL"]},
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=800,
    )

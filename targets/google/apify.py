"""Google Search - Apify.

Actor: apify~google-search-scraper  (144M runs)

"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  

ACTOR = "apify~google-search-scraper"
ENDPOINT = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"


def build_request(query):
   
    return {
        "method": "POST",
        "url": ENDPOINT,
        "params": {"timeout": 120, "memory": 1024},
        "json": {
            "queries": query,
            "maxPagesPerQuery": 1,
            "countryCode": "us",
            "languageCode": "en",
            "saveHtml": False,
            "saveHtmlToKeyValueStore": False,
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=2_000,
        require_json=["organicResults"],
        urls_file="queries.txt",
    )

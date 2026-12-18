"""eBay - Apify.

Actor: thescrappa~ebay-item-details-scraper

"""

import re
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run 

ACTOR = "thescrappa~ebay-item-details-scraper"
ENDPOINT = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"


def build_request(url):
    
    return {
        "method": "POST",
        "url": ENDPOINT,
        "params": {"timeout": 120, "memory": 1024},
        "json": {
            "item_ids": [{"item_id": re.search(r"/itm/(\d+)", url).group(1)}],
            "maxResults": 1,
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,

        require_json=["title"],
    )

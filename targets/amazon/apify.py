"""Amazon - Apify.

Actor: junglee~Amazon-crawler  (5.4M runs)

"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  

ACTOR = "junglee~Amazon-crawler"
ENDPOINT = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"


def build_request(url):
  
    return {
        "method": "POST",
        "url": ENDPOINT,
        "params": {"timeout": 120, "memory": 1024},
        "json": {
            "categoryOrProductUrls": [{"url": url}],
            "maxItemsPerStartUrl": 1,
            "countryCode": "US",
            "language": "en",
            "scrapeSellers": False,
            "useCaptchaSolver": False,
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=1_000,
    )

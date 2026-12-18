"""Yahoo Search (US) - Apify.

Actor: ivanvs~yahoo-scraper  
"""

import sys
from pathlib import Path
from urllib.parse import parse_qs, urlparse

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  

ACTOR = "ivanvs~yahoo-scraper"
ENDPOINT = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"


def _query(url, param="q"):
    
    return parse_qs(urlparse(url).query)[param][0]


def build_request(url):
    """One query per run."""
    return {
        "method": "POST",
        "url": ENDPOINT,
        "params": {"timeout": 120, "memory": 1024},
        "json": {
            "query": _query(url, "p"),

            "maxRecords": 20,
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=1_500,
    )

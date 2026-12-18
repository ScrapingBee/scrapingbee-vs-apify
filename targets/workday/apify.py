"""Workday (workday.com pages) - Apify.

Actor: apify~website-content-crawler 

"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run 

ACTOR = "apify~website-content-crawler"
ENDPOINT = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"


def build_request(url):
    
    return {
        "method": "POST",
        "url": ENDPOINT,
        "params": {"timeout": 120, "memory": 1024},
        "json": {
            "startUrls": [{"url": url}],
            "crawlerType": "cheerio",
            "maxCrawlPages": 1,
            "maxCrawlDepth": 0,
            "saveMarkdown": True,
            "removeCookieWarnings": True,
            "proxyConfiguration": {"useApifyProxy": True},
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=1_000,
    )

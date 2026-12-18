"""Gemini - Apify.

Actor: apify~gemini-search-scraper

"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  

ACTOR = "apify~gemini-search-scraper"
ENDPOINT = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"


def build_request(prompt):

    return {
        "method": "POST",
        "url": ENDPOINT,
        "params": {"timeout": 240, "memory": 1024},
        "json": {
            "queries": prompt,
            "countryCode": "us",
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=200,
        require_json=["text"],
        urls_file="../chatgpt/prompts.txt",
    )

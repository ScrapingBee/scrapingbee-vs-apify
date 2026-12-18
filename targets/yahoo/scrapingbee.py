"""Yahoo Search (US) - ScrapingBee HTML API.

Settings : stealth_proxy=true country_code=us block_resources=false
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  


def build_request(url):

    return {
        "method": "GET",
        "url": "https://app.scrapingbee.com/api/v1",
        "params": {
            "url": url,
            "render_js": "false",
            "device": "mobile",
            "country_code": "us",
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=40_000,
        expect=["algo", "searchCenterMiddle"],
    )

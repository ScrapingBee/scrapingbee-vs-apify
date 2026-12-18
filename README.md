# ScrapingBee vs Apify benchmark

One folder per target. Inside each: an input list, a `scrapingbee.py` and an
`apify.py`. Each script holds the request settings for that target and fires
it at every line in the list.

```
targets/zillow/
  urls.txt          <- the 1000 URLs (one per line)
  scrapingbee.py    <- premium_proxy=true, country_code=us, render_js=false
  apify.py          <- maxcopell/zillow-detail-scraper, run synchronously
```

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env     # paste the two API keys in
```

API Keys in `.env`

## Run

```bash
.venv/bin/python targets/zillow/scrapingbee.py
.venv/bin/python targets/zillow/apify.py
```

Useful flags:

```bash
--limit 50           # only the first 50 URLs (test before the full 1000)
--concurrency 5      # parallel requests (default: 10 SB, 5 Apify)
--dry-run            # print the request, send nothing
--urls other.txt     # use a different URL list
--abort-after 0      # disable the early-abort rule
--retries 1          # retry a failed URL once
--retry-delay 2      # seconds to wait before the retry
```

Run everything:

```bash
.venv/bin/python run_all.py                 # every target, both providers
.venv/bin/python run_all.py --provider apify --limit 100
```

## What you get

Each run writes `results/<target>_<provider>_<timestamp>/`:

| file | what's in it |
|---|---|
| `summary.json` | success rate, latency p50/p90/p95/p99, avg size, failure reasons |
| `requests.jsonl` | one line per request: status, latency, bytes, failure reason, credits |
| `request.json` | the exact request that was sent |
| `samples/` | first 10 successful responses, for judging content quality by eye |

And a summary in the terminal:

```
  success     947/1000  (94.7%)
  latency     p50 1832ms   p95 4210ms
  avg size    412 KB
  failures    blocked: 38, thin_content: 15
```

**Early abort:** if the first 100 requests all fail, the run stops instead of
burning the other 900. `--abort-after 0` disables it.


## Targets

| Target | Country | ScrapingBee endpoint |
|---|---|---|
| `airbnb` | US | HTML API |
| `amazon` | US | `/amazon/product` (JSON) |
| `bestbuy` | US | HTML API |
| `bing` | US | HTML API |
| `bol` | NL | HTML API |
| `brave` | US | HTML API |
| `chatgpt` | US | `/chatgpt` (JSON) |
| `duckduckgo` | US | HTML API |
| `ebay` | US | HTML API |
| `emag` | RO | HTML API |
| `gemini` | US | `/gemini` (JSON) |
| `google` | US | `/google` (JSON) |
| `ubereats` | US | HTML API |
| `walmart` | US | `/walmart/product` (JSON) |
| `workday` | US | HTML API |
| `yahoo` | US | HTML API |
| `zillow` | US | HTML API |

`gemini` has no list of its own — it reads `targets/chatgpt/prompts.txt` so
both AI targets answer the same prompts. `google` reads `queries.txt`.

## Tools

```bash
python tools/check_inputs.py                 # count/duplicates/host check on every list
python tools/calibrate.py --provider apify   # one live request per target, are the checks right
python tools/gen_queries.py                  # rebuild the search-query and prompt lists
python tools/collect_sitemaps.py             # rebuild urls.txt from public sitemaps
python tools/collect_via_scrapingbee.py      # same, for the sites behind a bot wall
```

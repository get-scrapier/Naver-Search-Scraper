"""Naver Search Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py
"""
from scrapier_naver_search import NaverSearch

client = NaverSearch()  # reads SCRAPIER_API_KEY

for hit in client.iter_search("서울 맛집", max_items=60):
    print(hit["position"], hit["result_type"],
          hit["source"], hit["title"][:40])

"""Official Python client for the Scrapier ``naver-search`` endpoint.

Scrape Naver search results — Korea's dominant search engine.

Searches Naver and walks the results, twenty a page, with the title, the
snippet, the link and which Naver vertical each result came from.

Naver, not Google, is where most Korean search happens, and its results
are dominated by its own blogs, cafés and shopping rather than the open
web. ``where`` selects the vertical.

::

    from scrapier_naver_search import NaverSearch

    client = NaverSearch(api_key="sk_live_...")   # or $SCRAPIER_API_KEY

    for hit in client.iter_search("서울 맛집", max_items=60):
        print(hit["position"], hit["result_type"],
              hit["source"], hit["title"][:40])

For many inputs at once there is ``client.bulk(...)``, which submits a
background job instead of paging.

:class:`AsyncNaverSearch` is the same surface, awaited.

One package per endpoint: this one wraps ``naver-search`` and nothing
else. See the README for the other Scrapier endpoint packages.

Create a key at https://app.scrapier.io/dashboard/api-keys.
"""
from ._endpoints import ENDPOINT, ITEMS_KEY, SLUG, BULK_INPUT_KEY
from ._http import DEFAULT_BASE_URL, ENV_API_KEY, ENV_BASE_URL
from ._version import __version__
from .async_client import AsyncNaverSearch
from .client import NaverSearch
from .errors import (
    APIError,
    AuthenticationError,
    BadRequestError,
    ConfigurationError,
    InsufficientCreditsError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ScrapeTimeoutError,
    ScrapierError,
    ServerError,
    ServiceUnavailableError,
    TransportError,
)
from .jobs import AsyncJob, Job
from .models import Page

__all__ = [
    "__version__",
    "NaverSearch",
    "AsyncNaverSearch",
    "Page",
    "Job",
    "AsyncJob",
    "ScrapierError",
    "ConfigurationError",
    "TransportError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ScrapeTimeoutError",
    "ServerError",
    "JobFailedError",
    "DEFAULT_BASE_URL",
    "ENV_API_KEY",
    "ENV_BASE_URL",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "BULK_INPUT_KEY",
]

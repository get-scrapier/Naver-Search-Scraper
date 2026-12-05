# Changelog

All notable changes to `scrapier-naver-search` are recorded here. This
project follows [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

First release. Wraps the `naver-search` endpoint.

### Added

- `NaverSearch` and `AsyncNaverSearch`, with identical surfaces.
- `search`, `iter_search` and `search_page`, bounded by `max_items` and `max_pages`, with a repeated-cursor guard so a server that re-serves a cursor cannot bill an endless loop.
- `bulk()` and `job()` for the v1 background job form, with `Job`/`AsyncJob` handles that poll, wait and reattach by id.
- A typed error hierarchy under `ScrapierError`, including `InsufficientCreditsError` carrying `.balance` and `.required`, and `RateLimitError` carrying `.retry_after`. 429/503/5xx and transport failures retry with jittered backoff; 400/401/404 and a 402 about the balance do not.
- `scrapier-naver-search` command-line tool, JSON-only on stdout.
- `fetch()` as an escape hatch for parameters not yet wrapped.
- `py.typed`, so type checkers see the annotations.

### Renamed parameters

The wire name is kept in `_params.py` and nowhere else:

- `query` for the wire's `queries`.

### Notes on the API

Measured against the live endpoint and documented in the README rather
than smoothed over:

- **``result_type`` and ``source`` matter more on Naver than on a
Western engine.** A blended ``nexearch`` page mixes Naver blog posts,
café threads, shopping cards, news and web results into one list.
Treating them all as organic web results mis-reads the page badly --
Naver's own properties dominate it by design.

- **``where`` is the lever that matters.** Searching one vertical gives
a comparable, rankable list; the blended default does not.

- **``displayed_link`` is for display only** -- it is Naver's breadcrumb
form. Use ``link`` for anything you intend to fetch.

- **The bulk job caps at 300 results per input**, the lowest cap in this
catalogue, so plan rank tracking around it.

[0.1.0]: https://github.com/devscraper-007/scrapier-naver-search/releases/tag/v0.1.0

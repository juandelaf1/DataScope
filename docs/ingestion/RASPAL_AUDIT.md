# RASPAL Read-Only Audit (Issues #17 and #18)

> Scope: a read-only audit of the local `RASPAL_SCRAPER` project and the `raspal`
> package. No scraper, crawler, browser, network request, download or data collection
> was run. This is not a legal opinion.

## Repository facts

| Item | Observation |
|---|---|
| Local path | `C:\Users\JUAN\Desktop\Proyectos\RASPAL_SCRAPER` (separate worktree/repository) |
| Remote | `https://github.com/juandelaf1/RASPAL_SCRAPER.git` |
| Audited commit | `55ea9ce` (`Merge pull request #1 from juandelaf1/docs/case-study`) |
| Package | `raspal` version `0.6.1` in `pyproject.toml` |
| License metadata | MIT (`LICENSE`, `pyproject.toml`) |
| Python | `>=3.11` |
| Core runtime | `scrapling`, `curl-cffi`, `browserforge`, `playwright`, `patchright`, `httpx`, `trafilatura`, `ollama`, `pyyaml` |
| Separate package | `raspal-discovery` `0.1.0` (stdlib-only URL discovery; separate distribution) |

## Interface observations

- `src/raspal/fetcher.py` declares `STATIC = "scrapling"`, `DYNAMIC = "playwright"` and
  `STEALTH = "stealth"` modes. It accepts an optional `ProxyConfig`.
- The fetcher uses a `Cache` backed by SQLite (`raspal_cache.sqlite` by default) and an
  `AutoThrottle` with per-engine delays and jitter.
- `src/raspal/compliance.py` parses `robots.txt`, exposes `can_fetch` and crawl delay,
  and **returns `True` when `robots.txt` cannot be read** ("proceeding with caution").
  That is a crawl signal, not legal authorization.
- The project has a CLI, fetcher/router/extractor/composer modules, an LLM client and a
  separate discovery package. Those capabilities are not used by DataScope.

## DataScope integration status

- DataScope does **not** import `raspal` or `raspal-discovery`.
- `raspal` is **not** declared in DataScope's `pyproject.toml`. The optional `raspal`
  extra was removed in PR #34. `scrapling` remains a core DataScope dependency from an
  earlier change but is not imported by DataScope code (see audit F10).
- No RASPAL cache, HTML, URLs, credentials or scraped rows were copied into DataScope.
- No DataScope source is authorized for scraping. The permission gate denies
  `es_infojobs`, `es_glassdoor`, job feeds and every other non-approved source.

## Risks if integrated

1. **Authorization confusion:** `robots.txt` allow/deny is not a license or contractual
   permission. DataScope must use the registry, not RASPAL's compliance output.
2. **Stealth/proxy capabilities:** stealth mode, browser fingerprinting, proxy support and
   retries can increase evasion and abuse risk. They need a specific authorized use case.
3. **Persistent cache:** SQLite caching can retain third-party HTML beyond the intended
   operation. It would need retention, purge and access controls.
4. **PII and free text:** scraped pages can contain names, contacts and descriptions.
   They must be minimized before storage; quarantine must not retain prohibited content.
5. **Supply-chain surface:** `scrapling`, `playwright`, `patchright`, `curl-cffi` and
   browser tooling expand the dependency and security surface.
6. **Rate/legal exposure:** throttling reduces load but does not establish permission,
   purpose limitation or redistribution rights.

## Decision

- #17 (local project audit): **completed read-only**. No integration, execution or data
  transfer is approved.
- #18 (`raspal` package audit): **completed read-only**. The package is not a DataScope
  dependency; do not add it without a reviewed dependency update and an authorized source.
- Keep `scrapling` unused or remove it in a separate dependency PR after confirming no
  import path needs it. Do not add scraping extras.
- Revisit only with documented source authorization, privacy/security review, fixture
  tests and a manual, dry-run-first connector.

# Klook API endpoint reference and client usage

This reference lists all 19 public Klook API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/klook`, `crawlora-klook`, and `crawlora-klook` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Klook locally; Crawlora is independent from and not endorsed by Klook or its owners.

The package tracks the public API contract revision `sha256:1b7f978f9d44b2047ac145048be4654dd93b81e0d6252fd7341c9c5b11cb019d` bundled with release `0.2.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `klook`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `activity` | `activity` | `klook.activity` | `GET /klook/activities/{activity_id}` | `activity_id` (path, required) | Get a Klook activity card |
| `attractionsCategories` | `attractions_categories` | `klook.attractions_categories` | `GET /klook/attractions/categories` | — | List Klook attraction categories |
| `attractionsDestinations` | `attractions_destinations` | `klook.attractions_destinations` | `GET /klook/attractions/destinations` | `city_id` (query, optional), `country_id` (query, optional) | Discover Klook attractions destinations |
| `attractionsHighlights` | `attractions_highlights` | `klook.attractions_highlights` | `GET /klook/attractions/highlights` | `city_id` (query, optional), `country_id` (query, optional), `type` (query, optional; values: `city`, `country`) | List curated Klook attraction highlight sections |
| `attractionsSearch` | `attractions_search` | `klook.attractions_search` | `GET /klook/attractions/search` | `city_id` (query, optional), `category_id` (query, optional), `sort` (query, optional; values: `recommended`, `bestselling`, `top_rated`, `price_low_to_high`, `newest`), `price_min` (query, optional), `price_max` (query, optional), `service_lang_tag` (query, optional), `duration_tag` (query, optional), `other_filters_tag` (query, optional), `page` (query, optional), `per_page` (query, optional) | Search Klook attractions by destination or category |
| `attractionsSuggest` | `attractions_suggest` | `klook.attractions_suggest` | `GET /klook/attractions/suggest` | `query` (query, required), `limit` (query, optional) | Autocomplete Klook attractions, cities and countries |
| `categories` | `categories` | `klook.categories` | `GET /klook/categories` | — | List Klook activity categories |
| `cities` | `cities` | `klook.cities` | `GET /klook/cities` | `scope` (query, optional; values: `city`, `country`), `query` (query, optional), `page` (query, optional), `per_page` (query, optional) | List every Klook city or country destination |
| `destinations` | `destinations` | `klook.destinations` | `GET /klook/destinations` | — | List Klook countries and destination areas |
| `hot` | `hot` | `klook.hot` | `GET /klook/hot` | — | List Klook hot destinations and activities |
| `interests` | `interests` | `klook.interests` | `GET /klook/interests` | — | List Klook interest topics |
| `recommendations` | `recommendations` | `klook.recommendations` | `GET /klook/recommendations` | `city_id` (query, optional) | Get Klook curated category recommendations |
| `reviews` | `reviews` | `klook.reviews` | `GET /klook/reviews` | `city_id` (query, required), `vertical` (query, optional; values: `experiences`, `attractions`) | List recent Klook reviews for a city |
| `search` | `search` | `klook.search` | `GET /klook/search` | `query` (query, optional), `city_id` (query, optional), `category_id` (query, optional), `sort` (query, optional; values: `recommended`, `bestselling`, `top_rated`, `price_low_to_high`, `newest`), `price_min` (query, optional), `price_max` (query, optional), `interest_tag` (query, optional), `service_lang_tag` (query, optional), `duration_tag` (query, optional), `other_filters_tag` (query, optional), `page` (query, optional), `per_page` (query, optional) | Search Klook travel activities |
| `searchFilters` | `search_filters` | `klook.search_filters` | `GET /klook/search/filters` | `vertical` (query, optional; values: `experiences`, `attractions`), `city_id` (query, optional), `category_id` (query, optional) | Get Klook search filter metadata |
| `searchHotKeywords` | `search_hot_keywords` | `klook.search_hot_keywords` | `GET /klook/search/hot-keywords` | `city_id` (query, optional), `country_id` (query, optional) | Get Klook hot search keywords and topic tabs |
| `searchUnified` | `search_unified` | `klook.search_unified` | `GET /klook/search/unified` | `query` (query, required) | Search Klook across product verticals |
| `suggest` | `suggest` | `klook.suggest` | `GET /klook/suggest` | `query` (query, required), `limit` (query, optional) | Autocomplete Klook activities, cities and countries |
| `verticals` | `verticals` | `klook.verticals` | `GET /klook/verticals` | — | List Klook product verticals |

## Client forms

- JavaScript: import `KlookClient` (also exported as `Client`) from `@crawlora-org/klook`; use `new KlookClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `KlookClient` (also exported as `Client`) from `crawlora_klook`; use `with KlookClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncKlookClient`, used with `async with` and `await`.
- Rust: add `crawlora-klook` with Cargo; import `Client` and the generated operation parameter struct, then call `client.klook.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-klook/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.

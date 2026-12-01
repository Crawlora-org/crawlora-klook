# Klook clients for Crawlora

Official Crawlora client packages for the hosted Klook API. Access 19 API endpoints covering public activity and attraction discovery, destinations, and reviews from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Klook locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Klook or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/klook`](javascript/README.md)
- Python: [`crawlora-klook`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-klook`](go.mod)
- Ruby: [`crawlora-klook`](ruby/README.md)
- Java: [`net.crawlora:crawlora-klook:0.2.0`](java/README.md)
- PHP: [`crawlora/klook`](php/README.md)
- Rust: [`crawlora-klook`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 19 selected public Klook API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/klook/activities/{activity_id}` | `klook-activity` | Get a Klook activity card |
| `GET` | `/klook/attractions/categories` | `klook-attractions-categories` | List Klook attraction categories |
| `GET` | `/klook/attractions/destinations` | `klook-attractions-destinations` | Discover Klook attractions destinations |
| `GET` | `/klook/attractions/highlights` | `klook-attractions-highlights` | List curated Klook attraction highlight sections |
| `GET` | `/klook/attractions/search` | `klook-attractions-search` | Search Klook attractions by destination or category |
| `GET` | `/klook/attractions/suggest` | `klook-attractions-suggest` | Autocomplete Klook attractions, cities and countries |
| `GET` | `/klook/categories` | `klook-categories` | List Klook activity categories |
| `GET` | `/klook/cities` | `klook-cities` | List every Klook city or country destination |
| `GET` | `/klook/destinations` | `klook-destinations` | List Klook countries and destination areas |
| `GET` | `/klook/hot` | `klook-hot` | List Klook hot destinations and activities |
| `GET` | `/klook/interests` | `klook-interests` | List Klook interest topics |
| `GET` | `/klook/recommendations` | `klook-recommendations` | Get Klook curated category recommendations |
| `GET` | `/klook/reviews` | `klook-reviews` | List recent Klook reviews for a city |
| `GET` | `/klook/search` | `klook-search` | Search Klook travel activities |
| `GET` | `/klook/search/filters` | `klook-search-filters` | Get Klook search filter metadata |
| `GET` | `/klook/search/hot-keywords` | `klook-search-hot-keywords` | Get Klook hot search keywords and topic tabs |
| `GET` | `/klook/search/unified` | `klook-search-unified` | Search Klook across product verticals |
| `GET` | `/klook/suggest` | `klook-suggest` | Autocomplete Klook activities, cities and countries |
| `GET` | `/klook/verticals` | `klook-verticals` | List Klook product verticals |

## License

MIT. See [LICENSE](LICENSE).

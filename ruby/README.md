# Crawlora Klook API client for Ruby (`crawlora-klook`)

This Ruby gem calls Crawlora's hosted Klook API at `https://api.crawlora.net/api/v1`. It exposes 19 endpoints covering public activity and attraction discovery, destinations, and reviews; it does not call or scrape Klook directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-ruby-pricing)

## Install

```ruby
gem "crawlora-klook"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/klook"

client = Crawlora::Klook::Client.new
result = client.request("klook-search", JSON.parse("{\"query\": \"sample\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 19 API operations.

```ruby
client = Crawlora::Klook::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Klook API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-klook/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-klook) for account setup, the API operation reference, and release history.

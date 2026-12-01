# Crawlora Klook API client for PHP (`crawlora/klook`)

This PHP package calls Crawlora's hosted Klook API at `https://api.crawlora.net/api/v1`. It exposes 19 endpoints covering public activity and attraction discovery, destinations, and reviews. It does not call or scrape Klook directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-php-pricing)

## Install

```sh
composer require crawlora/klook
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Klook\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("klook-search", ['query' => 'sample']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 19 API operations.

## Supported Klook API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-klook/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-klook). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-klook/blob/main/docs/usage.md).

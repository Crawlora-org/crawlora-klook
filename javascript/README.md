# @crawlora-org/klook — Klook API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Klook API.
It exposes 19 API endpoints for public activity and attraction discovery, destinations, and reviews through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-javascript-homepage). It does not run a browser or scrape Klook locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Klook or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-javascript-pricing)

## Install

```sh
npm install @crawlora-org/klook
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { KlookClient } from "@crawlora-org/klook";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new KlookClient({ apiKey });
const result1 = await client.categories({});
console.log(result1);
const result2 = await client.search({ query: "museum", city_id: 28 });
console.log(result2);
```

The client also exports `Client` as an alias for `KlookClient`. Operation
methods are available directly in camelCase and through the `klook`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-klook/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-klook/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Klook API endpoints

This package exposes each route below as a direct method and through the `klook` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-klook/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.

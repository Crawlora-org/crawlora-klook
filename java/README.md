# Crawlora Klook API client for Java

The official Java client for Crawlora's hosted Klook API. It exposes 19 endpoints covering public activity and attraction discovery, destinations, and reviews. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-klook</artifactId>
  <version>0.2.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-java-console) to get an API key.

```java
import net.crawlora.klook.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.activity(Map.ofEntries(Map.entry("activity_id", 1)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Klook API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-klook/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-klook)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-java-api-docs)

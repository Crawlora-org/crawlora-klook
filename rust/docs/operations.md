# Crawlora Klook Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `19`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| klook | `klook.activity` | `klook-activity` | `GET /klook/activities/{activity_id}` | `activity_id` (path i64 required) | `ApiKeyAuth` | `KlookActivityResponse` |  |
| klook | `klook.attractions_categories` | `klook-attractions-categories` | `GET /klook/attractions/categories` | none | `ApiKeyAuth` | `KlookAttractionsCategoriesResponse` |  |
| klook | `klook.attractions_destinations` | `klook-attractions-destinations` | `GET /klook/attractions/destinations` | `city_id` (query i64)<br>`country_id` (query i64) | `ApiKeyAuth` | `KlookAttractionsDestinationsResponse` |  |
| klook | `klook.attractions_highlights` | `klook-attractions-highlights` | `GET /klook/attractions/highlights` | `city_id` (query i64)<br>`country_id` (query i64)<br>`type` (query String enum{city, country}) | `ApiKeyAuth` | `KlookAttractionsHighlightsResponse` |  |
| klook | `klook.attractions_search` | `klook-attractions-search` | `GET /klook/attractions/search` | `city_id` (query i64)<br>`category_id` (query i64)<br>`sort` (query String enum{recommended, bestselling, top_rated, price_low_to_high, newest})<br>`price_min` (query i64)<br>`price_max` (query i64)<br>`service_lang_tag` (query i64)<br>`duration_tag` (query i64)<br>`other_filters_tag` (query i64)<br>`page` (query i64)<br>`per_page` (query i64) | `ApiKeyAuth` | `KlookAttractionsSearchResponse` |  |
| klook | `klook.attractions_suggest` | `klook-attractions-suggest` | `GET /klook/attractions/suggest` | `query` (query String required)<br>`limit` (query i64) | `ApiKeyAuth` | `KlookAttractionsSuggestResponse` |  |
| klook | `klook.categories` | `klook-categories` | `GET /klook/categories` | none | `ApiKeyAuth` | `KlookCategoriesResponse` |  |
| klook | `klook.cities` | `klook-cities` | `GET /klook/cities` | `scope` (query String enum{city, country})<br>`query` (query String)<br>`page` (query i64)<br>`per_page` (query i64) | `ApiKeyAuth` | `KlookCitiesResponse` |  |
| klook | `klook.destinations` | `klook-destinations` | `GET /klook/destinations` | none | `ApiKeyAuth` | `KlookDestinationsResponse` |  |
| klook | `klook.hot` | `klook-hot` | `GET /klook/hot` | none | `ApiKeyAuth` | `KlookHotResponse` |  |
| klook | `klook.interests` | `klook-interests` | `GET /klook/interests` | none | `ApiKeyAuth` | `KlookInterestsResponse` |  |
| klook | `klook.recommendations` | `klook-recommendations` | `GET /klook/recommendations` | `city_id` (query i64) | `ApiKeyAuth` | `KlookRecommendationsResponse` |  |
| klook | `klook.reviews` | `klook-reviews` | `GET /klook/reviews` | `city_id` (query i64 required)<br>`vertical` (query String enum{experiences, attractions}) | `ApiKeyAuth` | `KlookReviewsResponse` |  |
| klook | `klook.search` | `klook-search` | `GET /klook/search` | `query` (query String)<br>`city_id` (query i64)<br>`category_id` (query i64)<br>`sort` (query String enum{recommended, bestselling, top_rated, price_low_to_high, newest})<br>`price_min` (query i64)<br>`price_max` (query i64)<br>`interest_tag` (query i64)<br>`service_lang_tag` (query i64)<br>`duration_tag` (query i64)<br>`other_filters_tag` (query i64)<br>`page` (query i64)<br>`per_page` (query i64) | `ApiKeyAuth` | `KlookSearchResponse` |  |
| klook | `klook.search_filters` | `klook-search-filters` | `GET /klook/search/filters` | `vertical` (query String enum{experiences, attractions})<br>`city_id` (query i64)<br>`category_id` (query i64) | `ApiKeyAuth` | `KlookSearchFiltersResponse` |  |
| klook | `klook.search_hot_keywords` | `klook-search-hot-keywords` | `GET /klook/search/hot-keywords` | `city_id` (query i64)<br>`country_id` (query i64) | `ApiKeyAuth` | `KlookSearchHotKeywordsResponse` |  |
| klook | `klook.search_unified` | `klook-search-unified` | `GET /klook/search/unified` | `query` (query String required) | `ApiKeyAuth` | `KlookSearchUnifiedResponse` |  |
| klook | `klook.suggest` | `klook-suggest` | `GET /klook/suggest` | `query` (query String required)<br>`limit` (query i64) | `ApiKeyAuth` | `KlookSuggestResponse` |  |
| klook | `klook.verticals` | `klook-verticals` | `GET /klook/verticals` | none | `ApiKeyAuth` | `KlookVerticalsResponse` |  |

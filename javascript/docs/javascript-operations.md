# Crawlora Klook JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `19`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| klook | `klook.activity` | `klook-activity` | `GET /klook/activities/{activity_id}` | `activity_id` (path number required) | `ApiKeyAuth` | `KlookActivityResponse` |  |
| klook | `klook.attractionsCategories` | `klook-attractions-categories` | `GET /klook/attractions/categories` | none | `ApiKeyAuth` | `KlookAttractionsCategoriesResponse` |  |
| klook | `klook.attractionsDestinations` | `klook-attractions-destinations` | `GET /klook/attractions/destinations` | `city_id` (query number)<br>`country_id` (query number) | `ApiKeyAuth` | `KlookAttractionsDestinationsResponse` |  |
| klook | `klook.attractionsHighlights` | `klook-attractions-highlights` | `GET /klook/attractions/highlights` | `city_id` (query number)<br>`country_id` (query number)<br>`type` (query "city" \| "country") | `ApiKeyAuth` | `KlookAttractionsHighlightsResponse` |  |
| klook | `klook.attractionsSearch` | `klook-attractions-search` | `GET /klook/attractions/search` | `city_id` (query number)<br>`category_id` (query number)<br>`sort` (query "recommended" \| "bestselling" \| "top_rated" \| "price_low_to_high" \| "newest")<br>`price_min` (query number)<br>`price_max` (query number)<br>`service_lang_tag` (query number)<br>`duration_tag` (query number)<br>`other_filters_tag` (query number)<br>`page` (query number)<br>`per_page` (query number) | `ApiKeyAuth` | `KlookAttractionsSearchResponse` |  |
| klook | `klook.attractionsSuggest` | `klook-attractions-suggest` | `GET /klook/attractions/suggest` | `query` (query string required)<br>`limit` (query number) | `ApiKeyAuth` | `KlookAttractionsSuggestResponse` |  |
| klook | `klook.categories` | `klook-categories` | `GET /klook/categories` | none | `ApiKeyAuth` | `KlookCategoriesResponse` |  |
| klook | `klook.cities` | `klook-cities` | `GET /klook/cities` | `scope` (query "city" \| "country")<br>`query` (query string)<br>`page` (query number)<br>`per_page` (query number) | `ApiKeyAuth` | `KlookCitiesResponse` |  |
| klook | `klook.destinations` | `klook-destinations` | `GET /klook/destinations` | none | `ApiKeyAuth` | `KlookDestinationsResponse` |  |
| klook | `klook.hot` | `klook-hot` | `GET /klook/hot` | none | `ApiKeyAuth` | `KlookHotResponse` |  |
| klook | `klook.interests` | `klook-interests` | `GET /klook/interests` | none | `ApiKeyAuth` | `KlookInterestsResponse` |  |
| klook | `klook.recommendations` | `klook-recommendations` | `GET /klook/recommendations` | `city_id` (query number) | `ApiKeyAuth` | `KlookRecommendationsResponse` |  |
| klook | `klook.reviews` | `klook-reviews` | `GET /klook/reviews` | `city_id` (query number required)<br>`vertical` (query "experiences" \| "attractions") | `ApiKeyAuth` | `KlookReviewsResponse` |  |
| klook | `klook.search` | `klook-search` | `GET /klook/search` | `query` (query string)<br>`city_id` (query number)<br>`category_id` (query number)<br>`sort` (query "recommended" \| "bestselling" \| "top_rated" \| "price_low_to_high" \| "newest")<br>`price_min` (query number)<br>`price_max` (query number)<br>`interest_tag` (query number)<br>`service_lang_tag` (query number)<br>`duration_tag` (query number)<br>`other_filters_tag` (query number)<br>`page` (query number)<br>`per_page` (query number) | `ApiKeyAuth` | `KlookSearchResponse` |  |
| klook | `klook.searchFilters` | `klook-search-filters` | `GET /klook/search/filters` | `vertical` (query "experiences" \| "attractions")<br>`city_id` (query number)<br>`category_id` (query number) | `ApiKeyAuth` | `KlookSearchFiltersResponse` |  |
| klook | `klook.searchHotKeywords` | `klook-search-hot-keywords` | `GET /klook/search/hot-keywords` | `city_id` (query number)<br>`country_id` (query number) | `ApiKeyAuth` | `KlookSearchHotKeywordsResponse` |  |
| klook | `klook.searchUnified` | `klook-search-unified` | `GET /klook/search/unified` | `query` (query string required) | `ApiKeyAuth` | `KlookSearchUnifiedResponse` |  |
| klook | `klook.suggest` | `klook-suggest` | `GET /klook/suggest` | `query` (query string required)<br>`limit` (query number) | `ApiKeyAuth` | `KlookSuggestResponse` |  |
| klook | `klook.verticals` | `klook-verticals` | `GET /klook/verticals` | none | `ApiKeyAuth` | `KlookVerticalsResponse` |  |

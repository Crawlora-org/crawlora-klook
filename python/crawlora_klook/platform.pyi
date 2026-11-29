from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelKlookVerticalsResponse = TypedDict('ModelKlookVerticalsResponse', {
    'count': NotRequired[int],
    'verticals': NotRequired[list[ModelKlookVertical]],
}, total=False)

ModelKlookVertical = TypedDict('ModelKlookVertical', {
    'children': NotRequired[list[ModelKlookVertical]],
    'icon_url': NotRequired[str],
    'name': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelKlookSuggestResponse = TypedDict('ModelKlookSuggestResponse', {
    'activities': NotRequired[list[ModelKlookSuggestActivity]],
    'cities': NotRequired[list[ModelKlookSuggestCity]],
    'countries': NotRequired[list[ModelKlookSuggestCountry]],
    'query': NotRequired[str],
}, total=False)

ModelKlookSuggestCountry = TypedDict('ModelKlookSuggestCountry', {
    'country_id': NotRequired[int],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelKlookSuggestCity = TypedDict('ModelKlookSuggestCity', {
    'banner_path': NotRequired[str],
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
    'country_name': NotRequired[str],
    'disabled': NotRequired[bool],
    'image_path': NotRequired[str],
    'keyword_level': NotRequired[int],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelKlookSuggestActivity = TypedDict('ModelKlookSuggestActivity', {
    'activity_id': NotRequired[int],
    'booked': NotRequired[str],
    'category_id': NotRequired[int],
    'category_name': NotRequired[str],
    'city_id': NotRequired[int],
    'city_name': NotRequired[str],
    'country_id': NotRequired[int],
    'country_name': NotRequired[str],
    'currency': NotRequired[str],
    'discount_percent': NotRequired[int],
    'from_price': NotRequired[str],
    'hot_state': NotRequired[str],
    'image_alt': NotRequired[str],
    'image_url': NotRequired[str],
    'latitude': NotRequired[float],
    'leaf_category_id': NotRequired[int],
    'leaf_category_name': NotRequired[str],
    'longitude': NotRequired[float],
    'market_price': NotRequired[str],
    'min_trip': NotRequired[int],
    'participant_count': NotRequired[int],
    'published': NotRequired[bool],
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
    'sell_price': NotRequired[str],
    'seo_description': NotRequired[str],
    'sold_out': NotRequired[bool],
    'start_time': NotRequired[str],
    'subtitle': NotRequired[str],
    'tags': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'video_url': NotRequired[str],
}, total=False)

ModelKlookUnifiedSearchResponse = TypedDict('ModelKlookUnifiedSearchResponse', {
    'activity_count': NotRequired[int],
    'query': NotRequired[str],
    'suggestions': NotRequired[list[ModelKlookUnifiedSuggestion]],
    'total_count': NotRequired[int],
}, total=False)

ModelKlookUnifiedSuggestion = TypedDict('ModelKlookUnifiedSuggestion', {
    'icon_url': NotRequired[str],
    'id': NotRequired[int],
    'is_vertical': NotRequired[bool],
    'score': NotRequired[float],
    'sub_title': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'upstream_type': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelKlookHotKeywordsResponse = TypedDict('ModelKlookHotKeywordsResponse', {
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
    'hot_words': NotRequired[list[ModelKlookHotKeyword]],
    'tabs': NotRequired[list[ModelKlookHotKeywordTab]],
    'title': NotRequired[str],
}, total=False)

ModelKlookHotKeywordTab = TypedDict('ModelKlookHotKeywordTab', {
    'items': NotRequired[list[ModelKlookHotKeywordTabItem]],
    'name': NotRequired[str],
}, total=False)

ModelKlookHotKeywordTabItem = TypedDict('ModelKlookHotKeywordTabItem', {
    'icon_url': NotRequired[str],
    'id': NotRequired[int],
    'price_text': NotRequired[str],
    'sub_title': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelKlookHotKeyword = TypedDict('ModelKlookHotKeyword', {
    'name': NotRequired[str],
    'query': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelKlookSearchFiltersResponse = TypedDict('ModelKlookSearchFiltersResponse', {
    'available_dates': NotRequired[list[str]],
    'category_id': NotRequired[int],
    'city_id': NotRequired[int],
    'destination': NotRequired[str],
    'destinations': NotRequired[list[ModelKlookFilterRegion]],
    'filters': NotRequired[list[ModelKlookFilterGroup]],
    'price': NotRequired[ModelKlookFilterPrice],
    'sort_options': NotRequired[list[str]],
    'vertical': NotRequired[str],
}, total=False)

ModelKlookFilterPrice = TypedDict('ModelKlookFilterPrice', {
    'currency': NotRequired[str],
    'from': NotRequired[str],
    'to': NotRequired[str],
}, total=False)

ModelKlookFilterGroup = TypedDict('ModelKlookFilterGroup', {
    'key': NotRequired[str],
    'options': NotRequired[list[ModelKlookFilterOption]],
    'title': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelKlookFilterOption = TypedDict('ModelKlookFilterOption', {
    'children': NotRequired[list[ModelKlookFilterOption]],
    'enabled': NotRequired[bool],
    'icon': NotRequired[str],
    'key': NotRequired[str],
    'show_type': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelKlookFilterRegion = TypedDict('ModelKlookFilterRegion', {
    'countries': NotRequired[list[ModelKlookFilterCountry]],
    'region_id': NotRequired[int],
    'region_name': NotRequired[str],
}, total=False)

ModelKlookFilterCountry = TypedDict('ModelKlookFilterCountry', {
    'cities': NotRequired[list[ModelKlookFilterCity]],
    'country_id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelKlookFilterCity = TypedDict('ModelKlookFilterCity', {
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
    'country_name': NotRequired[str],
    'disabled': NotRequired[bool],
    'name': NotRequired[str],
}, total=False)

ModelKlookSearchResponse = TypedDict('ModelKlookSearchResponse', {
    'activities': NotRequired[list[ModelKlookActivitySummary]],
    'category_id': NotRequired[int],
    'city_id': NotRequired[int],
    'count': NotRequired[int],
    'destination': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'query': NotRequired[str],
    'sort': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelKlookActivitySummary = TypedDict('ModelKlookActivitySummary', {
    'activity_id': NotRequired[int],
    'booked': NotRequired[str],
    'category_id': NotRequired[int],
    'display_price_value': NotRequired[float],
    'image_alt': NotRequired[str],
    'image_url': NotRequired[str],
    'images': NotRequired[list[str]],
    'original_price_value': NotRequired[float],
    'participant_count': NotRequired[int],
    'price': NotRequired[ModelKlookPrice],
    'promo_tags': NotRequired[list[ModelKlookPromoTag]],
    'publish_status': NotRequired[int],
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
    'seo_description': NotRequired[str],
    'sold_out': NotRequired[bool],
    'summaries': NotRequired[list[str]],
    'tags': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'video_url': NotRequired[str],
}, total=False)

ModelKlookPromoTag = TypedDict('ModelKlookPromoTag', {
    'tag_key': NotRequired[str],
    'tag_text': NotRequired[str],
    'text': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelKlookPrice = TypedDict('ModelKlookPrice', {
    'currency': NotRequired[str],
    'currency_symbol': NotRequired[str],
    'discount_text': NotRequired[str],
    'from_price': NotRequired[str],
    'original_price': NotRequired[str],
    'sale_price': NotRequired[str],
    'to_price': NotRequired[str],
}, total=False)

ModelKlookReviewsResponse = TypedDict('ModelKlookReviewsResponse', {
    'city_id': NotRequired[int],
    'count': NotRequired[int],
    'reviews': NotRequired[list[ModelKlookReview]],
    'vertical': NotRequired[str],
}, total=False)

ModelKlookReview = TypedDict('ModelKlookReview', {
    'activity_title': NotRequired[str],
    'activity_url': NotRequired[str],
    'content': NotRequired[str],
    'review_id': NotRequired[int],
    'score': NotRequired[int],
    'time': NotRequired[str],
    'user_name': NotRequired[str],
}, total=False)

ModelKlookRecommendationsResponse = TypedDict('ModelKlookRecommendationsResponse', {
    'button_text': NotRequired[str],
    'button_url': NotRequired[str],
    'categories': NotRequired[list[ModelKlookRecommendationCategory]],
    'city_id': NotRequired[int],
    'count': NotRequired[int],
    'title': NotRequired[str],
}, total=False)

ModelKlookRecommendationCategory = TypedDict('ModelKlookRecommendationCategory', {
    'activities': NotRequired[list[ModelKlookActivitySummary]],
    'background_color': NotRequired[str],
    'icon': NotRequired[str],
    'see_more_url': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelKlookInterestsResponse = TypedDict('ModelKlookInterestsResponse', {
    'count': NotRequired[int],
    'interest_count': NotRequired[int],
    'interests': NotRequired[list[ModelKlookInterestEntry]],
}, total=False)

ModelKlookInterestEntry = TypedDict('ModelKlookInterestEntry', {
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
    'interest_id': NotRequired[int],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelKlookHotResponse = TypedDict('ModelKlookHotResponse', {
    'categories': NotRequired[ModelKlookHotGroup],
    'city_count': NotRequired[int],
    'groups': NotRequired[list[ModelKlookHotGroup]],
    'verticals': NotRequired[list[ModelKlookVertical]],
}, total=False)

ModelKlookHotGroup = TypedDict('ModelKlookHotGroup', {
    'name': NotRequired[str],
    'type': NotRequired[str],
    'values': NotRequired[list[ModelKlookHotValue]],
}, total=False)

ModelKlookHotValue = TypedDict('ModelKlookHotValue', {
    'business_name': NotRequired[str],
    'country_name': NotRequired[str],
    'favorite': NotRequired[bool],
    'hot_state': NotRequired[str],
    'id': NotRequired[int],
    'image_url': NotRequired[str],
    'instant': NotRequired[bool],
    'is_current_location': NotRequired[bool],
    'market_price': NotRequired[int],
    'market_price_text': NotRequired[str],
    'name': NotRequired[str],
    'participants': NotRequired[int],
    'participants_format': NotRequired[str],
    'score': NotRequired[float],
    'selling_price': NotRequired[int],
    'selling_price_text': NotRequired[str],
    'seo_url': NotRequired[str],
    'sold_out': NotRequired[bool],
    'start_time': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
    'video': NotRequired[bool],
}, total=False)

ModelKlookDestinationsResponse = TypedDict('ModelKlookDestinationsResponse', {
    'area_count': NotRequired[int],
    'city_count': NotRequired[int],
    'countries': NotRequired[list[ModelKlookCountry]],
    'country_count': NotRequired[int],
    'group_count': NotRequired[int],
    'regions': NotRequired[list[ModelKlookDestinationRegion]],
}, total=False)

ModelKlookDestinationRegion = TypedDict('ModelKlookDestinationRegion', {
    'areas': NotRequired[list[ModelKlookDestinationArea]],
    'groups': NotRequired[list[ModelKlookDestinationGroup]],
    'popular_names': NotRequired[list[str]],
    'region_name': NotRequired[str],
}, total=False)

ModelKlookDestinationGroup = TypedDict('ModelKlookDestinationGroup', {
    'area_type': NotRequired[int],
    'cities': NotRequired[list[ModelKlookDestinationArea]],
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
    'klook_id': NotRequired[int],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelKlookDestinationArea = TypedDict('ModelKlookDestinationArea', {
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelKlookCountry = TypedDict('ModelKlookCountry', {
    'country_code': NotRequired[str],
    'country_id': NotRequired[int],
    'name': NotRequired[str],
    'name_en': NotRequired[str],
}, total=False)

ModelKlookPlacesResponse = TypedDict('ModelKlookPlacesResponse', {
    'count': NotRequired[int],
    'entries': NotRequired[list[ModelKlookPlaceEntry]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'query': NotRequired[str],
    'scope': NotRequired[str],
    'sitemap_total': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelKlookPlaceEntry = TypedDict('ModelKlookPlaceEntry', {
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
    'last_modified': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelKlookCategoriesResponse = TypedDict('ModelKlookCategoriesResponse', {
    'categories': NotRequired[list[ModelKlookCategory]],
    'count': NotRequired[int],
}, total=False)

ModelKlookCategory = TypedDict('ModelKlookCategory', {
    'category_id': NotRequired[int],
    'children': NotRequired[list[ModelKlookCategory]],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelKlookAttractionsSearchResponse = TypedDict('ModelKlookAttractionsSearchResponse', {
    'activities': NotRequired[list[ModelKlookActivitySummary]],
    'category_id': NotRequired[int],
    'city_id': NotRequired[int],
    'count': NotRequired[int],
    'destination': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelKlookAttractionsHighlightsResponse = TypedDict('ModelKlookAttractionsHighlightsResponse', {
    'button_text': NotRequired[str],
    'button_url': NotRequired[str],
    'city_id': NotRequired[int],
    'count': NotRequired[int],
    'country_id': NotRequired[int],
    'groups': NotRequired[list[ModelKlookHighlightGroup]],
    'type': NotRequired[str],
}, total=False)

ModelKlookHighlightGroup = TypedDict('ModelKlookHighlightGroup', {
    'activities': NotRequired[list[ModelKlookActivitySummary]],
    'background_color': NotRequired[str],
    'color': NotRequired[str],
    'icon': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelKlookAttractionsDestinationsResponse = TypedDict('ModelKlookAttractionsDestinationsResponse', {
    'city_id': NotRequired[int],
    'countries': NotRequired[list[ModelKlookAttractionCountry]],
    'country_count': NotRequired[int],
    'country_id': NotRequired[int],
    'hot_cities': NotRequired[list[ModelKlookNearbyCity]],
    'nearby_cities': NotRequired[list[ModelKlookNearbyCity]],
}, total=False)

ModelKlookNearbyCity = TypedDict('ModelKlookNearbyCity', {
    'city_id': NotRequired[int],
    'distance_km': NotRequired[str],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelKlookAttractionCountry = TypedDict('ModelKlookAttractionCountry', {
    'activities': NotRequired[list[ModelKlookActivitySummary]],
    'country_id': NotRequired[int],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelKlookAttractionsCategoriesResponse = TypedDict('ModelKlookAttractionsCategoriesResponse', {
    'categories': NotRequired[list[ModelKlookCategory]],
    'count': NotRequired[int],
    'root': NotRequired[ModelKlookCategory],
}, total=False)

ModelKlookActivityResponse = TypedDict('ModelKlookActivityResponse', {
    'activity_id': NotRequired[int],
    'activity_type': NotRequired[str],
    'booked': NotRequired[str],
    'city_id': NotRequired[int],
    'city_name': NotRequired[str],
    'country_code': NotRequired[str],
    'country_id': NotRequired[int],
    'country_name': NotRequired[str],
    'date_description': NotRequired[str],
    'discount_percent': NotRequired[int],
    'first_publish_time': NotRequired[str],
    'hot_state': NotRequired[str],
    'image_file': NotRequired[str],
    'image_url': NotRequired[str],
    'language': NotRequired[str],
    'latitude': NotRequired[float],
    'leaf_category_id': NotRequired[int],
    'longitude': NotRequired[float],
    'min_trip': NotRequired[int],
    'package_count': NotRequired[int],
    'package_id': NotRequired[int],
    'price': NotRequired[ModelKlookPrice],
    'published': NotRequired[bool],
    'published_languages': NotRequired[list[str]],
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
    'sold_out': NotRequired[bool],
    'start_time': NotRequired[str],
    'sub_category_id': NotRequired[int],
    'tags': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'video_url': NotRequired[str],
}, total=False)

KlookActivityResponse = ModelKlookActivityResponse
KlookActivityParams = TypedDict('KlookActivityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'activity_id': Required[int],
}, total=False)

KlookAttractionsCategoriesResponse = ModelKlookAttractionsCategoriesResponse
KlookAttractionsCategoriesParams = TypedDict('KlookAttractionsCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

KlookAttractionsDestinationsResponse = ModelKlookAttractionsDestinationsResponse
KlookAttractionsDestinationsParams = TypedDict('KlookAttractionsDestinationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
}, total=False)

KlookAttractionsHighlightsResponse = ModelKlookAttractionsHighlightsResponse
KlookAttractionsHighlightsParams = TypedDict('KlookAttractionsHighlightsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
    'type': NotRequired[Literal['city', 'country']],
}, total=False)

KlookAttractionsSearchResponse = ModelKlookAttractionsSearchResponse
KlookAttractionsSearchParams = TypedDict('KlookAttractionsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'city_id': NotRequired[int],
    'category_id': NotRequired[int],
    'sort': NotRequired[Literal['recommended', 'bestselling', 'top_rated', 'price_low_to_high', 'newest']],
    'price_min': NotRequired[int],
    'price_max': NotRequired[int],
    'service_lang_tag': NotRequired[int],
    'duration_tag': NotRequired[int],
    'other_filters_tag': NotRequired[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

KlookAttractionsSuggestResponse = ModelKlookSuggestResponse
KlookAttractionsSuggestParams = TypedDict('KlookAttractionsSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

KlookCategoriesResponse = ModelKlookCategoriesResponse
KlookCategoriesParams = TypedDict('KlookCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

KlookCitiesResponse = ModelKlookPlacesResponse
KlookCitiesParams = TypedDict('KlookCitiesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'scope': NotRequired[Literal['city', 'country']],
    'query': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

KlookDestinationsResponse = ModelKlookDestinationsResponse
KlookDestinationsParams = TypedDict('KlookDestinationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

KlookHotResponse = ModelKlookHotResponse
KlookHotParams = TypedDict('KlookHotParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

KlookInterestsResponse = ModelKlookInterestsResponse
KlookInterestsParams = TypedDict('KlookInterestsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

KlookRecommendationsResponse = ModelKlookRecommendationsResponse
KlookRecommendationsParams = TypedDict('KlookRecommendationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'city_id': NotRequired[int],
}, total=False)

KlookReviewsResponse = ModelKlookReviewsResponse
KlookReviewsParams = TypedDict('KlookReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'city_id': Required[int],
    'vertical': NotRequired[Literal['experiences', 'attractions']],
}, total=False)

KlookSearchResponse = ModelKlookSearchResponse
KlookSearchParams = TypedDict('KlookSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': NotRequired[str],
    'city_id': NotRequired[int],
    'category_id': NotRequired[int],
    'sort': NotRequired[Literal['recommended', 'bestselling', 'top_rated', 'price_low_to_high', 'newest']],
    'price_min': NotRequired[int],
    'price_max': NotRequired[int],
    'interest_tag': NotRequired[int],
    'service_lang_tag': NotRequired[int],
    'duration_tag': NotRequired[int],
    'other_filters_tag': NotRequired[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

KlookSearchFiltersResponse = ModelKlookSearchFiltersResponse
KlookSearchFiltersParams = TypedDict('KlookSearchFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'vertical': NotRequired[Literal['experiences', 'attractions']],
    'city_id': NotRequired[int],
    'category_id': NotRequired[int],
}, total=False)

KlookSearchHotKeywordsResponse = ModelKlookHotKeywordsResponse
KlookSearchHotKeywordsParams = TypedDict('KlookSearchHotKeywordsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
}, total=False)

KlookSearchUnifiedResponse = ModelKlookUnifiedSearchResponse
KlookSearchUnifiedParams = TypedDict('KlookSearchUnifiedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
}, total=False)

KlookSuggestResponse = ModelKlookSuggestResponse
KlookSuggestParams = TypedDict('KlookSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

KlookVerticalsResponse = ModelKlookVerticalsResponse
KlookVerticalsParams = TypedDict('KlookVerticalsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class KlookGroup:
    @overload
    def activity(self, **params: Unpack[KlookActivityStreamParams]) -> BinaryIO: ...
    @overload
    def activity(self, **params: Unpack[KlookActivityTextResponseParams]) -> str: ...
    @overload
    def activity(self, **params: Unpack[KlookActivityDefaultParams]) -> KlookActivityResponse: ...
    @overload
    def attractions_categories(self, **params: Unpack[KlookAttractionsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def attractions_categories(self, **params: Unpack[KlookAttractionsCategoriesTextResponseParams]) -> str: ...
    @overload
    def attractions_categories(self, **params: Unpack[KlookAttractionsCategoriesDefaultParams]) -> KlookAttractionsCategoriesResponse: ...
    @overload
    def attractions_destinations(self, **params: Unpack[KlookAttractionsDestinationsStreamParams]) -> BinaryIO: ...
    @overload
    def attractions_destinations(self, **params: Unpack[KlookAttractionsDestinationsTextResponseParams]) -> str: ...
    @overload
    def attractions_destinations(self, **params: Unpack[KlookAttractionsDestinationsDefaultParams]) -> KlookAttractionsDestinationsResponse: ...
    @overload
    def attractions_highlights(self, **params: Unpack[KlookAttractionsHighlightsStreamParams]) -> BinaryIO: ...
    @overload
    def attractions_highlights(self, **params: Unpack[KlookAttractionsHighlightsTextResponseParams]) -> str: ...
    @overload
    def attractions_highlights(self, **params: Unpack[KlookAttractionsHighlightsDefaultParams]) -> KlookAttractionsHighlightsResponse: ...
    @overload
    def attractions_search(self, **params: Unpack[KlookAttractionsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def attractions_search(self, **params: Unpack[KlookAttractionsSearchTextResponseParams]) -> str: ...
    @overload
    def attractions_search(self, **params: Unpack[KlookAttractionsSearchDefaultParams]) -> KlookAttractionsSearchResponse: ...
    @overload
    def attractions_suggest(self, **params: Unpack[KlookAttractionsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def attractions_suggest(self, **params: Unpack[KlookAttractionsSuggestTextResponseParams]) -> str: ...
    @overload
    def attractions_suggest(self, **params: Unpack[KlookAttractionsSuggestDefaultParams]) -> KlookAttractionsSuggestResponse: ...
    @overload
    def categories(self, **params: Unpack[KlookCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[KlookCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[KlookCategoriesDefaultParams]) -> KlookCategoriesResponse: ...
    @overload
    def cities(self, **params: Unpack[KlookCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def cities(self, **params: Unpack[KlookCitiesTextResponseParams]) -> str: ...
    @overload
    def cities(self, **params: Unpack[KlookCitiesDefaultParams]) -> KlookCitiesResponse: ...
    @overload
    def destinations(self, **params: Unpack[KlookDestinationsStreamParams]) -> BinaryIO: ...
    @overload
    def destinations(self, **params: Unpack[KlookDestinationsTextResponseParams]) -> str: ...
    @overload
    def destinations(self, **params: Unpack[KlookDestinationsDefaultParams]) -> KlookDestinationsResponse: ...
    @overload
    def hot(self, **params: Unpack[KlookHotStreamParams]) -> BinaryIO: ...
    @overload
    def hot(self, **params: Unpack[KlookHotTextResponseParams]) -> str: ...
    @overload
    def hot(self, **params: Unpack[KlookHotDefaultParams]) -> KlookHotResponse: ...
    @overload
    def interests(self, **params: Unpack[KlookInterestsStreamParams]) -> BinaryIO: ...
    @overload
    def interests(self, **params: Unpack[KlookInterestsTextResponseParams]) -> str: ...
    @overload
    def interests(self, **params: Unpack[KlookInterestsDefaultParams]) -> KlookInterestsResponse: ...
    @overload
    def recommendations(self, **params: Unpack[KlookRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    def recommendations(self, **params: Unpack[KlookRecommendationsTextResponseParams]) -> str: ...
    @overload
    def recommendations(self, **params: Unpack[KlookRecommendationsDefaultParams]) -> KlookRecommendationsResponse: ...
    @overload
    def reviews(self, **params: Unpack[KlookReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[KlookReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[KlookReviewsDefaultParams]) -> KlookReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[KlookSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[KlookSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[KlookSearchDefaultParams]) -> KlookSearchResponse: ...
    @overload
    def search_filters(self, **params: Unpack[KlookSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def search_filters(self, **params: Unpack[KlookSearchFiltersTextResponseParams]) -> str: ...
    @overload
    def search_filters(self, **params: Unpack[KlookSearchFiltersDefaultParams]) -> KlookSearchFiltersResponse: ...
    @overload
    def search_hot_keywords(self, **params: Unpack[KlookSearchHotKeywordsStreamParams]) -> BinaryIO: ...
    @overload
    def search_hot_keywords(self, **params: Unpack[KlookSearchHotKeywordsTextResponseParams]) -> str: ...
    @overload
    def search_hot_keywords(self, **params: Unpack[KlookSearchHotKeywordsDefaultParams]) -> KlookSearchHotKeywordsResponse: ...
    @overload
    def search_unified(self, **params: Unpack[KlookSearchUnifiedStreamParams]) -> BinaryIO: ...
    @overload
    def search_unified(self, **params: Unpack[KlookSearchUnifiedTextResponseParams]) -> str: ...
    @overload
    def search_unified(self, **params: Unpack[KlookSearchUnifiedDefaultParams]) -> KlookSearchUnifiedResponse: ...
    @overload
    def suggest(self, **params: Unpack[KlookSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[KlookSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[KlookSuggestDefaultParams]) -> KlookSuggestResponse: ...
    @overload
    def verticals(self, **params: Unpack[KlookVerticalsStreamParams]) -> BinaryIO: ...
    @overload
    def verticals(self, **params: Unpack[KlookVerticalsTextResponseParams]) -> str: ...
    @overload
    def verticals(self, **params: Unpack[KlookVerticalsDefaultParams]) -> KlookVerticalsResponse: ...

OperationId = Literal[
    'klook-activity',
    'klook-attractions-categories',
    'klook-attractions-destinations',
    'klook-attractions-highlights',
    'klook-attractions-search',
    'klook-attractions-suggest',
    'klook-categories',
    'klook-cities',
    'klook-destinations',
    'klook-hot',
    'klook-interests',
    'klook-recommendations',
    'klook-reviews',
    'klook-search',
    'klook-search-filters',
    'klook-search-hot-keywords',
    'klook-search-unified',
    'klook-suggest',
    'klook-verticals',
]

class CrawloraClient:
    klook: KlookGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-activity'],
        params: KlookActivityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookActivityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-attractions-categories'],
        params: KlookAttractionsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookAttractionsCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-attractions-destinations'],
        params: KlookAttractionsDestinationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookAttractionsDestinationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-attractions-highlights'],
        params: KlookAttractionsHighlightsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookAttractionsHighlightsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-attractions-search'],
        params: KlookAttractionsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookAttractionsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-attractions-suggest'],
        params: KlookAttractionsSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookAttractionsSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-categories'],
        params: KlookCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-cities'],
        params: KlookCitiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookCitiesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-destinations'],
        params: KlookDestinationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookDestinationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-hot'],
        params: KlookHotParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookHotResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-interests'],
        params: KlookInterestsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookInterestsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-recommendations'],
        params: KlookRecommendationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookRecommendationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-reviews'],
        params: KlookReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-search'],
        params: KlookSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-search-filters'],
        params: KlookSearchFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookSearchFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-search-hot-keywords'],
        params: KlookSearchHotKeywordsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookSearchHotKeywordsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-search-unified'],
        params: KlookSearchUnifiedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookSearchUnifiedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-suggest'],
        params: KlookSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['klook-verticals'],
        params: KlookVerticalsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookVerticalsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-activity'],
        params: KlookActivityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookActivityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-attractions-categories'],
        params: KlookAttractionsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookAttractionsCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-attractions-destinations'],
        params: KlookAttractionsDestinationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookAttractionsDestinationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-attractions-highlights'],
        params: KlookAttractionsHighlightsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookAttractionsHighlightsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-attractions-search'],
        params: KlookAttractionsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookAttractionsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-attractions-suggest'],
        params: KlookAttractionsSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookAttractionsSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-categories'],
        params: KlookCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-cities'],
        params: KlookCitiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookCitiesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-destinations'],
        params: KlookDestinationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookDestinationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-hot'],
        params: KlookHotParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookHotResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-interests'],
        params: KlookInterestsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookInterestsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-recommendations'],
        params: KlookRecommendationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookRecommendationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-reviews'],
        params: KlookReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-search'],
        params: KlookSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-search-filters'],
        params: KlookSearchFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookSearchFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-search-hot-keywords'],
        params: KlookSearchHotKeywordsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookSearchHotKeywordsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-search-unified'],
        params: KlookSearchUnifiedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookSearchUnifiedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-suggest'],
        params: KlookSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['klook-verticals'],
        params: KlookVerticalsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KlookVerticalsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class KlookClient(CrawloraClient):
    def __enter__(self) -> KlookClient: ...
    @overload
    def activity(self, **params: Unpack[KlookActivityStreamParams]) -> BinaryIO: ...
    @overload
    def activity(self, **params: Unpack[KlookActivityTextResponseParams]) -> str: ...
    @overload
    def activity(self, **params: Unpack[KlookActivityDefaultParams]) -> KlookActivityResponse: ...
    @overload
    def attractions_categories(self, **params: Unpack[KlookAttractionsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def attractions_categories(self, **params: Unpack[KlookAttractionsCategoriesTextResponseParams]) -> str: ...
    @overload
    def attractions_categories(self, **params: Unpack[KlookAttractionsCategoriesDefaultParams]) -> KlookAttractionsCategoriesResponse: ...
    @overload
    def attractions_destinations(self, **params: Unpack[KlookAttractionsDestinationsStreamParams]) -> BinaryIO: ...
    @overload
    def attractions_destinations(self, **params: Unpack[KlookAttractionsDestinationsTextResponseParams]) -> str: ...
    @overload
    def attractions_destinations(self, **params: Unpack[KlookAttractionsDestinationsDefaultParams]) -> KlookAttractionsDestinationsResponse: ...
    @overload
    def attractions_highlights(self, **params: Unpack[KlookAttractionsHighlightsStreamParams]) -> BinaryIO: ...
    @overload
    def attractions_highlights(self, **params: Unpack[KlookAttractionsHighlightsTextResponseParams]) -> str: ...
    @overload
    def attractions_highlights(self, **params: Unpack[KlookAttractionsHighlightsDefaultParams]) -> KlookAttractionsHighlightsResponse: ...
    @overload
    def attractions_search(self, **params: Unpack[KlookAttractionsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def attractions_search(self, **params: Unpack[KlookAttractionsSearchTextResponseParams]) -> str: ...
    @overload
    def attractions_search(self, **params: Unpack[KlookAttractionsSearchDefaultParams]) -> KlookAttractionsSearchResponse: ...
    @overload
    def attractions_suggest(self, **params: Unpack[KlookAttractionsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def attractions_suggest(self, **params: Unpack[KlookAttractionsSuggestTextResponseParams]) -> str: ...
    @overload
    def attractions_suggest(self, **params: Unpack[KlookAttractionsSuggestDefaultParams]) -> KlookAttractionsSuggestResponse: ...
    @overload
    def categories(self, **params: Unpack[KlookCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[KlookCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[KlookCategoriesDefaultParams]) -> KlookCategoriesResponse: ...
    @overload
    def cities(self, **params: Unpack[KlookCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def cities(self, **params: Unpack[KlookCitiesTextResponseParams]) -> str: ...
    @overload
    def cities(self, **params: Unpack[KlookCitiesDefaultParams]) -> KlookCitiesResponse: ...
    @overload
    def destinations(self, **params: Unpack[KlookDestinationsStreamParams]) -> BinaryIO: ...
    @overload
    def destinations(self, **params: Unpack[KlookDestinationsTextResponseParams]) -> str: ...
    @overload
    def destinations(self, **params: Unpack[KlookDestinationsDefaultParams]) -> KlookDestinationsResponse: ...
    @overload
    def hot(self, **params: Unpack[KlookHotStreamParams]) -> BinaryIO: ...
    @overload
    def hot(self, **params: Unpack[KlookHotTextResponseParams]) -> str: ...
    @overload
    def hot(self, **params: Unpack[KlookHotDefaultParams]) -> KlookHotResponse: ...
    @overload
    def interests(self, **params: Unpack[KlookInterestsStreamParams]) -> BinaryIO: ...
    @overload
    def interests(self, **params: Unpack[KlookInterestsTextResponseParams]) -> str: ...
    @overload
    def interests(self, **params: Unpack[KlookInterestsDefaultParams]) -> KlookInterestsResponse: ...
    @overload
    def recommendations(self, **params: Unpack[KlookRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    def recommendations(self, **params: Unpack[KlookRecommendationsTextResponseParams]) -> str: ...
    @overload
    def recommendations(self, **params: Unpack[KlookRecommendationsDefaultParams]) -> KlookRecommendationsResponse: ...
    @overload
    def reviews(self, **params: Unpack[KlookReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[KlookReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[KlookReviewsDefaultParams]) -> KlookReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[KlookSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[KlookSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[KlookSearchDefaultParams]) -> KlookSearchResponse: ...
    @overload
    def search_filters(self, **params: Unpack[KlookSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def search_filters(self, **params: Unpack[KlookSearchFiltersTextResponseParams]) -> str: ...
    @overload
    def search_filters(self, **params: Unpack[KlookSearchFiltersDefaultParams]) -> KlookSearchFiltersResponse: ...
    @overload
    def search_hot_keywords(self, **params: Unpack[KlookSearchHotKeywordsStreamParams]) -> BinaryIO: ...
    @overload
    def search_hot_keywords(self, **params: Unpack[KlookSearchHotKeywordsTextResponseParams]) -> str: ...
    @overload
    def search_hot_keywords(self, **params: Unpack[KlookSearchHotKeywordsDefaultParams]) -> KlookSearchHotKeywordsResponse: ...
    @overload
    def search_unified(self, **params: Unpack[KlookSearchUnifiedStreamParams]) -> BinaryIO: ...
    @overload
    def search_unified(self, **params: Unpack[KlookSearchUnifiedTextResponseParams]) -> str: ...
    @overload
    def search_unified(self, **params: Unpack[KlookSearchUnifiedDefaultParams]) -> KlookSearchUnifiedResponse: ...
    @overload
    def suggest(self, **params: Unpack[KlookSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[KlookSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[KlookSuggestDefaultParams]) -> KlookSuggestResponse: ...
    @overload
    def verticals(self, **params: Unpack[KlookVerticalsStreamParams]) -> BinaryIO: ...
    @overload
    def verticals(self, **params: Unpack[KlookVerticalsTextResponseParams]) -> str: ...
    @overload
    def verticals(self, **params: Unpack[KlookVerticalsDefaultParams]) -> KlookVerticalsResponse: ...

class AsyncKlookClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncKlookClient: ...
    klook: _AsyncKlookGroup
    @overload
    async def activity(self, **params: Unpack[KlookActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def activity(self, **params: Unpack[KlookActivityTextResponseParams]) -> str: ...
    @overload
    async def activity(self, **params: Unpack[KlookActivityDefaultParams]) -> KlookActivityResponse: ...
    @overload
    async def attractions_categories(self, **params: Unpack[KlookAttractionsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def attractions_categories(self, **params: Unpack[KlookAttractionsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def attractions_categories(self, **params: Unpack[KlookAttractionsCategoriesDefaultParams]) -> KlookAttractionsCategoriesResponse: ...
    @overload
    async def attractions_destinations(self, **params: Unpack[KlookAttractionsDestinationsStreamParams]) -> BinaryIO: ...
    @overload
    async def attractions_destinations(self, **params: Unpack[KlookAttractionsDestinationsTextResponseParams]) -> str: ...
    @overload
    async def attractions_destinations(self, **params: Unpack[KlookAttractionsDestinationsDefaultParams]) -> KlookAttractionsDestinationsResponse: ...
    @overload
    async def attractions_highlights(self, **params: Unpack[KlookAttractionsHighlightsStreamParams]) -> BinaryIO: ...
    @overload
    async def attractions_highlights(self, **params: Unpack[KlookAttractionsHighlightsTextResponseParams]) -> str: ...
    @overload
    async def attractions_highlights(self, **params: Unpack[KlookAttractionsHighlightsDefaultParams]) -> KlookAttractionsHighlightsResponse: ...
    @overload
    async def attractions_search(self, **params: Unpack[KlookAttractionsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def attractions_search(self, **params: Unpack[KlookAttractionsSearchTextResponseParams]) -> str: ...
    @overload
    async def attractions_search(self, **params: Unpack[KlookAttractionsSearchDefaultParams]) -> KlookAttractionsSearchResponse: ...
    @overload
    async def attractions_suggest(self, **params: Unpack[KlookAttractionsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def attractions_suggest(self, **params: Unpack[KlookAttractionsSuggestTextResponseParams]) -> str: ...
    @overload
    async def attractions_suggest(self, **params: Unpack[KlookAttractionsSuggestDefaultParams]) -> KlookAttractionsSuggestResponse: ...
    @overload
    async def categories(self, **params: Unpack[KlookCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[KlookCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[KlookCategoriesDefaultParams]) -> KlookCategoriesResponse: ...
    @overload
    async def cities(self, **params: Unpack[KlookCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def cities(self, **params: Unpack[KlookCitiesTextResponseParams]) -> str: ...
    @overload
    async def cities(self, **params: Unpack[KlookCitiesDefaultParams]) -> KlookCitiesResponse: ...
    @overload
    async def destinations(self, **params: Unpack[KlookDestinationsStreamParams]) -> BinaryIO: ...
    @overload
    async def destinations(self, **params: Unpack[KlookDestinationsTextResponseParams]) -> str: ...
    @overload
    async def destinations(self, **params: Unpack[KlookDestinationsDefaultParams]) -> KlookDestinationsResponse: ...
    @overload
    async def hot(self, **params: Unpack[KlookHotStreamParams]) -> BinaryIO: ...
    @overload
    async def hot(self, **params: Unpack[KlookHotTextResponseParams]) -> str: ...
    @overload
    async def hot(self, **params: Unpack[KlookHotDefaultParams]) -> KlookHotResponse: ...
    @overload
    async def interests(self, **params: Unpack[KlookInterestsStreamParams]) -> BinaryIO: ...
    @overload
    async def interests(self, **params: Unpack[KlookInterestsTextResponseParams]) -> str: ...
    @overload
    async def interests(self, **params: Unpack[KlookInterestsDefaultParams]) -> KlookInterestsResponse: ...
    @overload
    async def recommendations(self, **params: Unpack[KlookRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    async def recommendations(self, **params: Unpack[KlookRecommendationsTextResponseParams]) -> str: ...
    @overload
    async def recommendations(self, **params: Unpack[KlookRecommendationsDefaultParams]) -> KlookRecommendationsResponse: ...
    @overload
    async def reviews(self, **params: Unpack[KlookReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[KlookReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[KlookReviewsDefaultParams]) -> KlookReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[KlookSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[KlookSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[KlookSearchDefaultParams]) -> KlookSearchResponse: ...
    @overload
    async def search_filters(self, **params: Unpack[KlookSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def search_filters(self, **params: Unpack[KlookSearchFiltersTextResponseParams]) -> str: ...
    @overload
    async def search_filters(self, **params: Unpack[KlookSearchFiltersDefaultParams]) -> KlookSearchFiltersResponse: ...
    @overload
    async def search_hot_keywords(self, **params: Unpack[KlookSearchHotKeywordsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_hot_keywords(self, **params: Unpack[KlookSearchHotKeywordsTextResponseParams]) -> str: ...
    @overload
    async def search_hot_keywords(self, **params: Unpack[KlookSearchHotKeywordsDefaultParams]) -> KlookSearchHotKeywordsResponse: ...
    @overload
    async def search_unified(self, **params: Unpack[KlookSearchUnifiedStreamParams]) -> BinaryIO: ...
    @overload
    async def search_unified(self, **params: Unpack[KlookSearchUnifiedTextResponseParams]) -> str: ...
    @overload
    async def search_unified(self, **params: Unpack[KlookSearchUnifiedDefaultParams]) -> KlookSearchUnifiedResponse: ...
    @overload
    async def suggest(self, **params: Unpack[KlookSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[KlookSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[KlookSuggestDefaultParams]) -> KlookSuggestResponse: ...
    @overload
    async def verticals(self, **params: Unpack[KlookVerticalsStreamParams]) -> BinaryIO: ...
    @overload
    async def verticals(self, **params: Unpack[KlookVerticalsTextResponseParams]) -> str: ...
    @overload
    async def verticals(self, **params: Unpack[KlookVerticalsDefaultParams]) -> KlookVerticalsResponse: ...

class _AsyncKlookGroup:
    @overload
    async def activity(self, **params: Unpack[KlookActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def activity(self, **params: Unpack[KlookActivityTextResponseParams]) -> str: ...
    @overload
    async def activity(self, **params: Unpack[KlookActivityDefaultParams]) -> KlookActivityResponse: ...
    @overload
    async def attractions_categories(self, **params: Unpack[KlookAttractionsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def attractions_categories(self, **params: Unpack[KlookAttractionsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def attractions_categories(self, **params: Unpack[KlookAttractionsCategoriesDefaultParams]) -> KlookAttractionsCategoriesResponse: ...
    @overload
    async def attractions_destinations(self, **params: Unpack[KlookAttractionsDestinationsStreamParams]) -> BinaryIO: ...
    @overload
    async def attractions_destinations(self, **params: Unpack[KlookAttractionsDestinationsTextResponseParams]) -> str: ...
    @overload
    async def attractions_destinations(self, **params: Unpack[KlookAttractionsDestinationsDefaultParams]) -> KlookAttractionsDestinationsResponse: ...
    @overload
    async def attractions_highlights(self, **params: Unpack[KlookAttractionsHighlightsStreamParams]) -> BinaryIO: ...
    @overload
    async def attractions_highlights(self, **params: Unpack[KlookAttractionsHighlightsTextResponseParams]) -> str: ...
    @overload
    async def attractions_highlights(self, **params: Unpack[KlookAttractionsHighlightsDefaultParams]) -> KlookAttractionsHighlightsResponse: ...
    @overload
    async def attractions_search(self, **params: Unpack[KlookAttractionsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def attractions_search(self, **params: Unpack[KlookAttractionsSearchTextResponseParams]) -> str: ...
    @overload
    async def attractions_search(self, **params: Unpack[KlookAttractionsSearchDefaultParams]) -> KlookAttractionsSearchResponse: ...
    @overload
    async def attractions_suggest(self, **params: Unpack[KlookAttractionsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def attractions_suggest(self, **params: Unpack[KlookAttractionsSuggestTextResponseParams]) -> str: ...
    @overload
    async def attractions_suggest(self, **params: Unpack[KlookAttractionsSuggestDefaultParams]) -> KlookAttractionsSuggestResponse: ...
    @overload
    async def categories(self, **params: Unpack[KlookCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[KlookCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[KlookCategoriesDefaultParams]) -> KlookCategoriesResponse: ...
    @overload
    async def cities(self, **params: Unpack[KlookCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def cities(self, **params: Unpack[KlookCitiesTextResponseParams]) -> str: ...
    @overload
    async def cities(self, **params: Unpack[KlookCitiesDefaultParams]) -> KlookCitiesResponse: ...
    @overload
    async def destinations(self, **params: Unpack[KlookDestinationsStreamParams]) -> BinaryIO: ...
    @overload
    async def destinations(self, **params: Unpack[KlookDestinationsTextResponseParams]) -> str: ...
    @overload
    async def destinations(self, **params: Unpack[KlookDestinationsDefaultParams]) -> KlookDestinationsResponse: ...
    @overload
    async def hot(self, **params: Unpack[KlookHotStreamParams]) -> BinaryIO: ...
    @overload
    async def hot(self, **params: Unpack[KlookHotTextResponseParams]) -> str: ...
    @overload
    async def hot(self, **params: Unpack[KlookHotDefaultParams]) -> KlookHotResponse: ...
    @overload
    async def interests(self, **params: Unpack[KlookInterestsStreamParams]) -> BinaryIO: ...
    @overload
    async def interests(self, **params: Unpack[KlookInterestsTextResponseParams]) -> str: ...
    @overload
    async def interests(self, **params: Unpack[KlookInterestsDefaultParams]) -> KlookInterestsResponse: ...
    @overload
    async def recommendations(self, **params: Unpack[KlookRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    async def recommendations(self, **params: Unpack[KlookRecommendationsTextResponseParams]) -> str: ...
    @overload
    async def recommendations(self, **params: Unpack[KlookRecommendationsDefaultParams]) -> KlookRecommendationsResponse: ...
    @overload
    async def reviews(self, **params: Unpack[KlookReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[KlookReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[KlookReviewsDefaultParams]) -> KlookReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[KlookSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[KlookSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[KlookSearchDefaultParams]) -> KlookSearchResponse: ...
    @overload
    async def search_filters(self, **params: Unpack[KlookSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def search_filters(self, **params: Unpack[KlookSearchFiltersTextResponseParams]) -> str: ...
    @overload
    async def search_filters(self, **params: Unpack[KlookSearchFiltersDefaultParams]) -> KlookSearchFiltersResponse: ...
    @overload
    async def search_hot_keywords(self, **params: Unpack[KlookSearchHotKeywordsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_hot_keywords(self, **params: Unpack[KlookSearchHotKeywordsTextResponseParams]) -> str: ...
    @overload
    async def search_hot_keywords(self, **params: Unpack[KlookSearchHotKeywordsDefaultParams]) -> KlookSearchHotKeywordsResponse: ...
    @overload
    async def search_unified(self, **params: Unpack[KlookSearchUnifiedStreamParams]) -> BinaryIO: ...
    @overload
    async def search_unified(self, **params: Unpack[KlookSearchUnifiedTextResponseParams]) -> str: ...
    @overload
    async def search_unified(self, **params: Unpack[KlookSearchUnifiedDefaultParams]) -> KlookSearchUnifiedResponse: ...
    @overload
    async def suggest(self, **params: Unpack[KlookSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[KlookSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[KlookSuggestDefaultParams]) -> KlookSuggestResponse: ...
    @overload
    async def verticals(self, **params: Unpack[KlookVerticalsStreamParams]) -> BinaryIO: ...
    @overload
    async def verticals(self, **params: Unpack[KlookVerticalsTextResponseParams]) -> str: ...
    @overload
    async def verticals(self, **params: Unpack[KlookVerticalsDefaultParams]) -> KlookVerticalsResponse: ...

KlookActivityDefaultParams = TypedDict('KlookActivityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'activity_id': Required[int],
}, total=False)

KlookActivityTextResponseParams = TypedDict('KlookActivityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'activity_id': Required[int],
}, total=False)

KlookActivityStreamParams = TypedDict('KlookActivityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'activity_id': Required[int],
}, total=False)

KlookAttractionsCategoriesDefaultParams = TypedDict('KlookAttractionsCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

KlookAttractionsCategoriesTextResponseParams = TypedDict('KlookAttractionsCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

KlookAttractionsCategoriesStreamParams = TypedDict('KlookAttractionsCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

KlookAttractionsDestinationsDefaultParams = TypedDict('KlookAttractionsDestinationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
}, total=False)

KlookAttractionsDestinationsTextResponseParams = TypedDict('KlookAttractionsDestinationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
}, total=False)

KlookAttractionsDestinationsStreamParams = TypedDict('KlookAttractionsDestinationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
}, total=False)

KlookAttractionsHighlightsDefaultParams = TypedDict('KlookAttractionsHighlightsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
    'type': NotRequired[Literal['city', 'country']],
}, total=False)

KlookAttractionsHighlightsTextResponseParams = TypedDict('KlookAttractionsHighlightsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
    'type': NotRequired[Literal['city', 'country']],
}, total=False)

KlookAttractionsHighlightsStreamParams = TypedDict('KlookAttractionsHighlightsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
    'type': NotRequired[Literal['city', 'country']],
}, total=False)

KlookAttractionsSearchDefaultParams = TypedDict('KlookAttractionsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'city_id': NotRequired[int],
    'category_id': NotRequired[int],
    'sort': NotRequired[Literal['recommended', 'bestselling', 'top_rated', 'price_low_to_high', 'newest']],
    'price_min': NotRequired[int],
    'price_max': NotRequired[int],
    'service_lang_tag': NotRequired[int],
    'duration_tag': NotRequired[int],
    'other_filters_tag': NotRequired[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

KlookAttractionsSearchTextResponseParams = TypedDict('KlookAttractionsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'city_id': NotRequired[int],
    'category_id': NotRequired[int],
    'sort': NotRequired[Literal['recommended', 'bestselling', 'top_rated', 'price_low_to_high', 'newest']],
    'price_min': NotRequired[int],
    'price_max': NotRequired[int],
    'service_lang_tag': NotRequired[int],
    'duration_tag': NotRequired[int],
    'other_filters_tag': NotRequired[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

KlookAttractionsSearchStreamParams = TypedDict('KlookAttractionsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'city_id': NotRequired[int],
    'category_id': NotRequired[int],
    'sort': NotRequired[Literal['recommended', 'bestselling', 'top_rated', 'price_low_to_high', 'newest']],
    'price_min': NotRequired[int],
    'price_max': NotRequired[int],
    'service_lang_tag': NotRequired[int],
    'duration_tag': NotRequired[int],
    'other_filters_tag': NotRequired[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

KlookAttractionsSuggestDefaultParams = TypedDict('KlookAttractionsSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

KlookAttractionsSuggestTextResponseParams = TypedDict('KlookAttractionsSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

KlookAttractionsSuggestStreamParams = TypedDict('KlookAttractionsSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

KlookCategoriesDefaultParams = TypedDict('KlookCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

KlookCategoriesTextResponseParams = TypedDict('KlookCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

KlookCategoriesStreamParams = TypedDict('KlookCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

KlookCitiesDefaultParams = TypedDict('KlookCitiesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'scope': NotRequired[Literal['city', 'country']],
    'query': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

KlookCitiesTextResponseParams = TypedDict('KlookCitiesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'scope': NotRequired[Literal['city', 'country']],
    'query': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

KlookCitiesStreamParams = TypedDict('KlookCitiesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'scope': NotRequired[Literal['city', 'country']],
    'query': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

KlookDestinationsDefaultParams = TypedDict('KlookDestinationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

KlookDestinationsTextResponseParams = TypedDict('KlookDestinationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

KlookDestinationsStreamParams = TypedDict('KlookDestinationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

KlookHotDefaultParams = TypedDict('KlookHotDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

KlookHotTextResponseParams = TypedDict('KlookHotTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

KlookHotStreamParams = TypedDict('KlookHotStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

KlookInterestsDefaultParams = TypedDict('KlookInterestsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

KlookInterestsTextResponseParams = TypedDict('KlookInterestsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

KlookInterestsStreamParams = TypedDict('KlookInterestsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

KlookRecommendationsDefaultParams = TypedDict('KlookRecommendationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'city_id': NotRequired[int],
}, total=False)

KlookRecommendationsTextResponseParams = TypedDict('KlookRecommendationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'city_id': NotRequired[int],
}, total=False)

KlookRecommendationsStreamParams = TypedDict('KlookRecommendationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'city_id': NotRequired[int],
}, total=False)

KlookReviewsDefaultParams = TypedDict('KlookReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'city_id': Required[int],
    'vertical': NotRequired[Literal['experiences', 'attractions']],
}, total=False)

KlookReviewsTextResponseParams = TypedDict('KlookReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'city_id': Required[int],
    'vertical': NotRequired[Literal['experiences', 'attractions']],
}, total=False)

KlookReviewsStreamParams = TypedDict('KlookReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'city_id': Required[int],
    'vertical': NotRequired[Literal['experiences', 'attractions']],
}, total=False)

KlookSearchDefaultParams = TypedDict('KlookSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': NotRequired[str],
    'city_id': NotRequired[int],
    'category_id': NotRequired[int],
    'sort': NotRequired[Literal['recommended', 'bestselling', 'top_rated', 'price_low_to_high', 'newest']],
    'price_min': NotRequired[int],
    'price_max': NotRequired[int],
    'interest_tag': NotRequired[int],
    'service_lang_tag': NotRequired[int],
    'duration_tag': NotRequired[int],
    'other_filters_tag': NotRequired[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

KlookSearchTextResponseParams = TypedDict('KlookSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': NotRequired[str],
    'city_id': NotRequired[int],
    'category_id': NotRequired[int],
    'sort': NotRequired[Literal['recommended', 'bestselling', 'top_rated', 'price_low_to_high', 'newest']],
    'price_min': NotRequired[int],
    'price_max': NotRequired[int],
    'interest_tag': NotRequired[int],
    'service_lang_tag': NotRequired[int],
    'duration_tag': NotRequired[int],
    'other_filters_tag': NotRequired[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

KlookSearchStreamParams = TypedDict('KlookSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': NotRequired[str],
    'city_id': NotRequired[int],
    'category_id': NotRequired[int],
    'sort': NotRequired[Literal['recommended', 'bestselling', 'top_rated', 'price_low_to_high', 'newest']],
    'price_min': NotRequired[int],
    'price_max': NotRequired[int],
    'interest_tag': NotRequired[int],
    'service_lang_tag': NotRequired[int],
    'duration_tag': NotRequired[int],
    'other_filters_tag': NotRequired[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

KlookSearchFiltersDefaultParams = TypedDict('KlookSearchFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'vertical': NotRequired[Literal['experiences', 'attractions']],
    'city_id': NotRequired[int],
    'category_id': NotRequired[int],
}, total=False)

KlookSearchFiltersTextResponseParams = TypedDict('KlookSearchFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'vertical': NotRequired[Literal['experiences', 'attractions']],
    'city_id': NotRequired[int],
    'category_id': NotRequired[int],
}, total=False)

KlookSearchFiltersStreamParams = TypedDict('KlookSearchFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'vertical': NotRequired[Literal['experiences', 'attractions']],
    'city_id': NotRequired[int],
    'category_id': NotRequired[int],
}, total=False)

KlookSearchHotKeywordsDefaultParams = TypedDict('KlookSearchHotKeywordsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
}, total=False)

KlookSearchHotKeywordsTextResponseParams = TypedDict('KlookSearchHotKeywordsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
}, total=False)

KlookSearchHotKeywordsStreamParams = TypedDict('KlookSearchHotKeywordsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'city_id': NotRequired[int],
    'country_id': NotRequired[int],
}, total=False)

KlookSearchUnifiedDefaultParams = TypedDict('KlookSearchUnifiedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
}, total=False)

KlookSearchUnifiedTextResponseParams = TypedDict('KlookSearchUnifiedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
}, total=False)

KlookSearchUnifiedStreamParams = TypedDict('KlookSearchUnifiedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
}, total=False)

KlookSuggestDefaultParams = TypedDict('KlookSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

KlookSuggestTextResponseParams = TypedDict('KlookSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

KlookSuggestStreamParams = TypedDict('KlookSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

KlookVerticalsDefaultParams = TypedDict('KlookVerticalsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

KlookVerticalsTextResponseParams = TypedDict('KlookVerticalsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

KlookVerticalsStreamParams = TypedDict('KlookVerticalsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

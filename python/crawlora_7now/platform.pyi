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
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelSevennowSuggestResponseDoc = TypedDict('ModelSevennowSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSevennowSuggestResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelSevennowSuggestResponse = TypedDict('ModelSevennowSuggestResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'suggestions': NotRequired[list[str]],
}, total=False)

ModelSevennowStoresResponseDoc = TypedDict('ModelSevennowStoresResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSevennowStoresResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelSevennowStoresResponse = TypedDict('ModelSevennowStoresResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'h3_index': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'query': NotRequired[str],
    'resolved_address': NotRequired[str],
    'source_url': NotRequired[str],
    'stores': NotRequired[list[ModelSevennowStore]],
}, total=False)

ModelSevennowStore = TypedDict('ModelSevennowStore', {
    'address': NotRequired[str],
    'alcohol_sale_hours': NotRequired[list[ModelSevennowStoreAlcoholDay]],
    'brand': NotRequired[str],
    'brand_logo_url': NotRequired[str],
    'city': NotRequired[str],
    'country': NotRequired[str],
    'county': NotRequired[str],
    'distance_miles': NotRequired[float],
    'dma': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'state': NotRequired[str],
    'store_category': NotRequired[str],
    'store_id': NotRequired[str],
    'zip': NotRequired[str],
}, total=False)

ModelSevennowStoreAlcoholDay = TypedDict('ModelSevennowStoreAlcoholDay', {
    'day': NotRequired[str],
    'windows': NotRequired[list[ModelSevennowStoreAlcoholWindow]],
}, total=False)

ModelSevennowStoreAlcoholWindow = TypedDict('ModelSevennowStoreAlcoholWindow', {
    'end_time': NotRequired[str],
    'start_time': NotRequired[str],
}, total=False)

ModelSevennowSearchResponseDoc = TypedDict('ModelSevennowSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSevennowSearchResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelSevennowSearchResponse = TypedDict('ModelSevennowSearchResponse', {
    'brands': NotRequired[list[ModelSevennowSearchBrand]],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelSevennowSearchItem]],
    'limit': NotRequired[int],
    'query': NotRequired[str],
    'skip': NotRequired[int],
    'source_url': NotRequired[str],
    'store_id': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSevennowSearchItem = TypedDict('ModelSevennowSearchItem', {
    'age_restricted': NotRequired[bool],
    'available': NotRequired[bool],
    'available_quantity': NotRequired[int],
    'bundle_id': NotRequired[str],
    'calories': NotRequired[str],
    'category': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'list_price_cents': NotRequired[int],
    'name': NotRequired[str],
    'price_cents': NotRequired[int],
    'product_id': NotRequired[str],
    'product_type': NotRequired[str],
    'promo_description': NotRequired[str],
    'promo_price_cents': NotRequired[int],
    'subcategory': NotRequired[str],
    'upc': NotRequired[str],
}, total=False)

ModelSevennowSearchBrand = TypedDict('ModelSevennowSearchBrand', {
    'brand_id': NotRequired[str],
    'brand_name': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'is_sponsored': NotRequired[bool],
    'logo_url': NotRequired[str],
    'rank': NotRequired[int],
}, total=False)

ModelSevennowPromotionResponseDoc = TypedDict('ModelSevennowPromotionResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSevennowPromotionResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelSevennowPromotionResponse = TypedDict('ModelSevennowPromotionResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelSevennowDealItem]],
    'limit': NotRequired[int],
    'promo_id': NotRequired[str],
    'promotion': NotRequired[ModelSevennowPromotionDetail],
    'skip': NotRequired[int],
    'source_url': NotRequired[str],
    'store_id': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSevennowPromotionDetail = TypedDict('ModelSevennowPromotionDetail', {
    'display_priority': NotRequired[int],
    'expiration_date': NotRequired[str],
    'id': NotRequired[str],
    'long_description': NotRequired[str],
    'mark_down_slins': NotRequired[list[str]],
    'name': NotRequired[str],
    'offer_type': NotRequired[str],
    'promo_price_cents': NotRequired[int],
    'promo_type': NotRequired[str],
    'short_description': NotRequired[str],
    'start_date': NotRequired[str],
    'terms': NotRequired[list[str]],
}, total=False)

ModelSevennowDealItem = TypedDict('ModelSevennowDealItem', {
    'age_restricted': NotRequired[bool],
    'available': NotRequired[bool],
    'available_quantity': NotRequired[int],
    'brand': NotRequired[str],
    'calories': NotRequired[str],
    'category': NotRequired[str],
    'category_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'price_cents': NotRequired[int],
    'product_id': NotRequired[str],
    'promos': NotRequired[list[ModelSevennowDealPromo]],
    'subcategory': NotRequired[str],
    'upc': NotRequired[str],
}, total=False)

ModelSevennowDealPromo = TypedDict('ModelSevennowDealPromo', {
    'expiration_date': NotRequired[str],
    'id': NotRequired[str],
    'long_description': NotRequired[str],
    'promo_price_cents': NotRequired[int],
    'promo_type': NotRequired[str],
    'short_description': NotRequired[str],
    'start_date': NotRequired[str],
}, total=False)

ModelSevennowProductResponseDoc = TypedDict('ModelSevennowProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSevennowProductResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelSevennowProductResponse = TypedDict('ModelSevennowProductResponse', {
    'age_restricted': NotRequired[bool],
    'allergens': NotRequired[str],
    'availability_message': NotRequired[str],
    'available': NotRequired[bool],
    'available_quantity': NotRequired[int],
    'brand': NotRequired[str],
    'calories': NotRequired[str],
    'category': NotRequired[str],
    'category_id': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'flavor_choices': NotRequired[list[str]],
    'flavor_name': NotRequired[str],
    'images': NotRequired[list[str]],
    'ingredients': NotRequired[list[str]],
    'limit_per_order': NotRequired[int],
    'name': NotRequired[str],
    'nutrition': NotRequired[list[ModelSevennowNutritionGroup]],
    'nutrition_disclaimers': NotRequired[list[str]],
    'price_cents': NotRequired[int],
    'product_id': NotRequired[str],
    'promos': NotRequired[list[ModelSevennowProductPromo]],
    'related_items': NotRequired[list[ModelSevennowRelatedProduct]],
    'size_choices': NotRequired[list[str]],
    'size_value': NotRequired[str],
    'slin': NotRequired[str],
    'source_url': NotRequired[str],
    'store_id': NotRequired[str],
    'tags': NotRequired[list[str]],
    'upc': NotRequired[str],
}, total=False)

ModelSevennowRelatedProduct = TypedDict('ModelSevennowRelatedProduct', {
    'brand': NotRequired[str],
    'calories': NotRequired[str],
    'category': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'flavor_name': NotRequired[str],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'product_id': NotRequired[str],
    'size_value': NotRequired[str],
}, total=False)

ModelSevennowProductPromo = TypedDict('ModelSevennowProductPromo', {
    'expiration_date': NotRequired[str],
    'id': NotRequired[str],
    'long_description': NotRequired[str],
    'promo_price_cents': NotRequired[int],
    'short_description': NotRequired[str],
    'start_date': NotRequired[str],
}, total=False)

ModelSevennowNutritionGroup = TypedDict('ModelSevennowNutritionGroup', {
    'entries': NotRequired[list[ModelSevennowNutritionEntry]],
    'group': NotRequired[str],
}, total=False)

ModelSevennowNutritionEntry = TypedDict('ModelSevennowNutritionEntry', {
    'name': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelSevennowPopularResponseDoc = TypedDict('ModelSevennowPopularResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSevennowPopularResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelSevennowPopularResponse = TypedDict('ModelSevennowPopularResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'region': NotRequired[str],
    'source_url': NotRequired[str],
    'store_id': NotRequired[str],
    'suggestions': NotRequired[list[str]],
    'vertical': NotRequired[str],
}, total=False)

ModelSevennowOffersResponseDoc = TypedDict('ModelSevennowOffersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSevennowOffersResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelSevennowOffersResponse = TypedDict('ModelSevennowOffersResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'offers': NotRequired[list[ModelSevennowOffer]],
    'source_url': NotRequired[str],
    'store_id': NotRequired[str],
}, total=False)

ModelSevennowOffer = TypedDict('ModelSevennowOffer', {
    'button_text': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'legal_terms': NotRequired[str],
    'name': NotRequired[str],
    'offer_id': NotRequired[str],
    'promo_ids': NotRequired[list[str]],
    'sort_order': NotRequired[int],
    'target_entity': NotRequired[str],
    'target_id': NotRequired[str],
    'target_url': NotRequired[str],
    'title': NotRequired[str],
    'web_image_url': NotRequired[str],
}, total=False)

ModelSevennowDealsResponseDoc = TypedDict('ModelSevennowDealsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSevennowDealsResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelSevennowDealsResponse = TypedDict('ModelSevennowDealsResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelSevennowDealItem]],
    'limit': NotRequired[int],
    'skip': NotRequired[int],
    'source_url': NotRequired[str],
    'stats': NotRequired[ModelSevennowDealsStats],
    'store_id': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSevennowDealsStats = TypedDict('ModelSevennowDealsStats', {
    'available': NotRequired[int],
    'out_of_stock': NotRequired[int],
    'percentage_available': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelSevennowCombosResponseDoc = TypedDict('ModelSevennowCombosResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSevennowCombosResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelSevennowCombosResponse = TypedDict('ModelSevennowCombosResponse', {
    'combos': NotRequired[list[ModelSevennowCombo]],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'store_id': NotRequired[str],
}, total=False)

ModelSevennowCombo = TypedDict('ModelSevennowCombo', {
    'available': NotRequired[bool],
    'bundle_id': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'promo_id': NotRequired[str],
    'tags': NotRequired[list[str]],
}, total=False)

ModelSevennowComboResponseDoc = TypedDict('ModelSevennowComboResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSevennowComboResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelSevennowComboResponse = TypedDict('ModelSevennowComboResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'groups': NotRequired[list[ModelSevennowComboGroup]],
    'promo_id': NotRequired[str],
    'source_url': NotRequired[str],
    'store_id': NotRequired[str],
    'terms': NotRequired[ModelSevennowComboTerms],
}, total=False)

ModelSevennowComboTerms = TypedDict('ModelSevennowComboTerms', {
    'description': NotRequired[str],
    'legal_terms': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelSevennowComboGroup = TypedDict('ModelSevennowComboGroup', {
    'extras': NotRequired[dict[str, Any]],
    'is_primary': NotRequired[bool],
    'items': NotRequired[list[ModelSevennowDealItem]],
    'name': NotRequired[str],
    'quantity': NotRequired[int],
}, total=False)

ModelSevennowCategoryResponseDoc = TypedDict('ModelSevennowCategoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSevennowCategoryResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelSevennowCategoryResponse = TypedDict('ModelSevennowCategoryResponse', {
    'category_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'skip': NotRequired[int],
    'source_url': NotRequired[str],
    'stats': NotRequired[ModelSevennowCategoryStats],
    'store_id': NotRequired[str],
    'subcategories': NotRequired[list[ModelSevennowCategorySubcategory]],
}, total=False)

ModelSevennowCategorySubcategory = TypedDict('ModelSevennowCategorySubcategory', {
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelSevennowCategoryItem]],
    'name': NotRequired[str],
}, total=False)

ModelSevennowCategoryItem = TypedDict('ModelSevennowCategoryItem', {
    'age_restricted': NotRequired[bool],
    'available': NotRequired[bool],
    'available_quantity': NotRequired[int],
    'calories': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'price_cents': NotRequired[int],
    'product_id': NotRequired[str],
    'promo_description': NotRequired[str],
    'promo_price_cents': NotRequired[int],
    'subcategory': NotRequired[str],
    'upc': NotRequired[str],
}, total=False)

ModelSevennowCategoryStats = TypedDict('ModelSevennowCategoryStats', {
    'available': NotRequired[int],
    'out_of_stock': NotRequired[int],
    'percentage_available': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelSevennowCategoriesResponseDoc = TypedDict('ModelSevennowCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSevennowCategoriesResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelSevennowCategoriesResponse = TypedDict('ModelSevennowCategoriesResponse', {
    'count': NotRequired[int],
    'departments': NotRequired[list[ModelSevennowCategoryRef]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'shelves': NotRequired[list[ModelSevennowCategoryRef]],
    'source_url': NotRequired[str],
    'store_id': NotRequired[str],
}, total=False)

ModelSevennowCategoryRef = TypedDict('ModelSevennowCategoryRef', {
    'display_order': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'item_count': NotRequired[int],
    'kind': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelSevennowCatalogResponseDoc = TypedDict('ModelSevennowCatalogResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSevennowCatalogResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelSevennowCatalogResponse = TypedDict('ModelSevennowCatalogResponse', {
    'active_items': NotRequired[int],
    'categories': NotRequired[list[ModelSevennowCatalogCategory]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'out_of_stock_items': NotRequired[int],
    'sections': NotRequired[list[ModelSevennowCatalogSection]],
    'skip': NotRequired[int],
    'source_url': NotRequired[str],
    'store_id': NotRequired[str],
}, total=False)

ModelSevennowCatalogSection = TypedDict('ModelSevennowCatalogSection', {
    'count': NotRequired[int],
    'display_order': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelSevennowCatalogItem]],
    'name': NotRequired[str],
    'section_id': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSevennowCatalogItem = TypedDict('ModelSevennowCatalogItem', {
    'age_restricted': NotRequired[bool],
    'brand': NotRequired[str],
    'calories': NotRequired[str],
    'category': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'flavor_name': NotRequired[str],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'original_price_cents': NotRequired[int],
    'product_id': NotRequired[str],
    'promo_description': NotRequired[str],
    'promo_price_cents': NotRequired[int],
    'subcategory': NotRequired[str],
    'upc': NotRequired[str],
}, total=False)

ModelSevennowCatalogCategory = TypedDict('ModelSevennowCatalogCategory', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

SevenNowCatalogResponse = ModelSevennowCatalogResponseDoc
SevenNowCatalogParams = TypedDict('SevenNowCatalogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowCategoriesResponse = ModelSevennowCategoriesResponseDoc
SevenNowCategoriesParams = TypedDict('SevenNowCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

SevenNowCategoryResponse = ModelSevennowCategoryResponseDoc
SevenNowCategoryParams = TypedDict('SevenNowCategoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'store_id': Required[str],
    'category_id': Required[str],
    'subcategory': NotRequired[str],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowComboResponse = ModelSevennowComboResponseDoc
SevenNowComboParams = TypedDict('SevenNowComboParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'promo_id': Required[str],
    'store_id': Required[str],
}, total=False)

SevenNowCombosResponse = ModelSevennowCombosResponseDoc
SevenNowCombosParams = TypedDict('SevenNowCombosParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

SevenNowDealsResponse = ModelSevennowDealsResponseDoc
SevenNowDealsParams = TypedDict('SevenNowDealsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowOffersResponse = ModelSevennowOffersResponseDoc
SevenNowOffersParams = TypedDict('SevenNowOffersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

SevenNowPopularResponse = ModelSevennowPopularResponseDoc
SevenNowPopularParams = TypedDict('SevenNowPopularParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'store_id': NotRequired[str],
    'vertical': NotRequired[Literal['convenience', 'restaurant', 'global']],
}, total=False)

SevenNowProductResponse = ModelSevennowProductResponseDoc
SevenNowProductParams = TypedDict('SevenNowProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'product_id': Required[str],
    'store_id': NotRequired[str],
}, total=False)

SevenNowPromotionResponse = ModelSevennowPromotionResponseDoc
SevenNowPromotionParams = TypedDict('SevenNowPromotionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'promo_id': Required[str],
    'store_id': Required[str],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowSearchResponse = ModelSevennowSearchResponseDoc
SevenNowSearchParams = TypedDict('SevenNowSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'store_id': Required[str],
    'q': Required[str],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowStoresResponse = ModelSevennowStoresResponseDoc
SevenNowStoresParams = TypedDict('SevenNowStoresParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'address': Required[str],
}, total=False)

SevenNowSuggestResponse = ModelSevennowSuggestResponseDoc
SevenNowSuggestParams = TypedDict('SevenNowSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'vertical': NotRequired[Literal['convenience', 'restaurant', 'global']],
}, total=False)

class SevenNowGroup:
    @overload
    def catalog(self, **params: Unpack[SevenNowCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def catalog(self, **params: Unpack[SevenNowCatalogTextResponseParams]) -> str: ...
    @overload
    def catalog(self, **params: Unpack[SevenNowCatalogDefaultParams]) -> SevenNowCatalogResponse: ...
    @overload
    def categories(self, **params: Unpack[SevenNowCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[SevenNowCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[SevenNowCategoriesDefaultParams]) -> SevenNowCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[SevenNowCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[SevenNowCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[SevenNowCategoryDefaultParams]) -> SevenNowCategoryResponse: ...
    @overload
    def combo(self, **params: Unpack[SevenNowComboStreamParams]) -> BinaryIO: ...
    @overload
    def combo(self, **params: Unpack[SevenNowComboTextResponseParams]) -> str: ...
    @overload
    def combo(self, **params: Unpack[SevenNowComboDefaultParams]) -> SevenNowComboResponse: ...
    @overload
    def combos(self, **params: Unpack[SevenNowCombosStreamParams]) -> BinaryIO: ...
    @overload
    def combos(self, **params: Unpack[SevenNowCombosTextResponseParams]) -> str: ...
    @overload
    def combos(self, **params: Unpack[SevenNowCombosDefaultParams]) -> SevenNowCombosResponse: ...
    @overload
    def deals(self, **params: Unpack[SevenNowDealsStreamParams]) -> BinaryIO: ...
    @overload
    def deals(self, **params: Unpack[SevenNowDealsTextResponseParams]) -> str: ...
    @overload
    def deals(self, **params: Unpack[SevenNowDealsDefaultParams]) -> SevenNowDealsResponse: ...
    @overload
    def offers(self, **params: Unpack[SevenNowOffersStreamParams]) -> BinaryIO: ...
    @overload
    def offers(self, **params: Unpack[SevenNowOffersTextResponseParams]) -> str: ...
    @overload
    def offers(self, **params: Unpack[SevenNowOffersDefaultParams]) -> SevenNowOffersResponse: ...
    @overload
    def popular(self, **params: Unpack[SevenNowPopularStreamParams]) -> BinaryIO: ...
    @overload
    def popular(self, **params: Unpack[SevenNowPopularTextResponseParams]) -> str: ...
    @overload
    def popular(self, **params: Unpack[SevenNowPopularDefaultParams]) -> SevenNowPopularResponse: ...
    @overload
    def product(self, **params: Unpack[SevenNowProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[SevenNowProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[SevenNowProductDefaultParams]) -> SevenNowProductResponse: ...
    @overload
    def promotion(self, **params: Unpack[SevenNowPromotionStreamParams]) -> BinaryIO: ...
    @overload
    def promotion(self, **params: Unpack[SevenNowPromotionTextResponseParams]) -> str: ...
    @overload
    def promotion(self, **params: Unpack[SevenNowPromotionDefaultParams]) -> SevenNowPromotionResponse: ...
    @overload
    def search(self, **params: Unpack[SevenNowSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[SevenNowSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[SevenNowSearchDefaultParams]) -> SevenNowSearchResponse: ...
    @overload
    def stores(self, **params: Unpack[SevenNowStoresStreamParams]) -> BinaryIO: ...
    @overload
    def stores(self, **params: Unpack[SevenNowStoresTextResponseParams]) -> str: ...
    @overload
    def stores(self, **params: Unpack[SevenNowStoresDefaultParams]) -> SevenNowStoresResponse: ...
    @overload
    def suggest(self, **params: Unpack[SevenNowSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[SevenNowSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[SevenNowSuggestDefaultParams]) -> SevenNowSuggestResponse: ...

OperationId = Literal[
    '7now-catalog',
    '7now-categories',
    '7now-category',
    '7now-combo',
    '7now-combos',
    '7now-deals',
    '7now-offers',
    '7now-popular',
    '7now-product',
    '7now-promotion',
    '7now-search',
    '7now-stores',
    '7now-suggest',
]

class CrawloraClient:
    seven_now: SevenNowGroup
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
        operation_id: Literal['7now-catalog'],
        params: SevenNowCatalogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowCatalogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['7now-categories'],
        params: SevenNowCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['7now-category'],
        params: SevenNowCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowCategoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['7now-combo'],
        params: SevenNowComboParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowComboResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['7now-combos'],
        params: SevenNowCombosParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowCombosResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['7now-deals'],
        params: SevenNowDealsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowDealsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['7now-offers'],
        params: SevenNowOffersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowOffersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['7now-popular'],
        params: SevenNowPopularParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowPopularResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['7now-product'],
        params: SevenNowProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['7now-promotion'],
        params: SevenNowPromotionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowPromotionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['7now-search'],
        params: SevenNowSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['7now-stores'],
        params: SevenNowStoresParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowStoresResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['7now-suggest'],
        params: SevenNowSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowSuggestResponse: ...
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
        operation_id: Literal['7now-catalog'],
        params: SevenNowCatalogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowCatalogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['7now-categories'],
        params: SevenNowCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['7now-category'],
        params: SevenNowCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowCategoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['7now-combo'],
        params: SevenNowComboParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowComboResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['7now-combos'],
        params: SevenNowCombosParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowCombosResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['7now-deals'],
        params: SevenNowDealsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowDealsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['7now-offers'],
        params: SevenNowOffersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowOffersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['7now-popular'],
        params: SevenNowPopularParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowPopularResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['7now-product'],
        params: SevenNowProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['7now-promotion'],
        params: SevenNowPromotionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowPromotionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['7now-search'],
        params: SevenNowSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['7now-stores'],
        params: SevenNowStoresParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowStoresResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['7now-suggest'],
        params: SevenNowSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SevenNowSuggestResponse: ...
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

class SevenNowClient(CrawloraClient):
    def __enter__(self) -> SevenNowClient: ...
    @overload
    def catalog(self, **params: Unpack[SevenNowCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def catalog(self, **params: Unpack[SevenNowCatalogTextResponseParams]) -> str: ...
    @overload
    def catalog(self, **params: Unpack[SevenNowCatalogDefaultParams]) -> SevenNowCatalogResponse: ...
    @overload
    def categories(self, **params: Unpack[SevenNowCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[SevenNowCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[SevenNowCategoriesDefaultParams]) -> SevenNowCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[SevenNowCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[SevenNowCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[SevenNowCategoryDefaultParams]) -> SevenNowCategoryResponse: ...
    @overload
    def combo(self, **params: Unpack[SevenNowComboStreamParams]) -> BinaryIO: ...
    @overload
    def combo(self, **params: Unpack[SevenNowComboTextResponseParams]) -> str: ...
    @overload
    def combo(self, **params: Unpack[SevenNowComboDefaultParams]) -> SevenNowComboResponse: ...
    @overload
    def combos(self, **params: Unpack[SevenNowCombosStreamParams]) -> BinaryIO: ...
    @overload
    def combos(self, **params: Unpack[SevenNowCombosTextResponseParams]) -> str: ...
    @overload
    def combos(self, **params: Unpack[SevenNowCombosDefaultParams]) -> SevenNowCombosResponse: ...
    @overload
    def deals(self, **params: Unpack[SevenNowDealsStreamParams]) -> BinaryIO: ...
    @overload
    def deals(self, **params: Unpack[SevenNowDealsTextResponseParams]) -> str: ...
    @overload
    def deals(self, **params: Unpack[SevenNowDealsDefaultParams]) -> SevenNowDealsResponse: ...
    @overload
    def offers(self, **params: Unpack[SevenNowOffersStreamParams]) -> BinaryIO: ...
    @overload
    def offers(self, **params: Unpack[SevenNowOffersTextResponseParams]) -> str: ...
    @overload
    def offers(self, **params: Unpack[SevenNowOffersDefaultParams]) -> SevenNowOffersResponse: ...
    @overload
    def popular(self, **params: Unpack[SevenNowPopularStreamParams]) -> BinaryIO: ...
    @overload
    def popular(self, **params: Unpack[SevenNowPopularTextResponseParams]) -> str: ...
    @overload
    def popular(self, **params: Unpack[SevenNowPopularDefaultParams]) -> SevenNowPopularResponse: ...
    @overload
    def product(self, **params: Unpack[SevenNowProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[SevenNowProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[SevenNowProductDefaultParams]) -> SevenNowProductResponse: ...
    @overload
    def promotion(self, **params: Unpack[SevenNowPromotionStreamParams]) -> BinaryIO: ...
    @overload
    def promotion(self, **params: Unpack[SevenNowPromotionTextResponseParams]) -> str: ...
    @overload
    def promotion(self, **params: Unpack[SevenNowPromotionDefaultParams]) -> SevenNowPromotionResponse: ...
    @overload
    def search(self, **params: Unpack[SevenNowSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[SevenNowSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[SevenNowSearchDefaultParams]) -> SevenNowSearchResponse: ...
    @overload
    def stores(self, **params: Unpack[SevenNowStoresStreamParams]) -> BinaryIO: ...
    @overload
    def stores(self, **params: Unpack[SevenNowStoresTextResponseParams]) -> str: ...
    @overload
    def stores(self, **params: Unpack[SevenNowStoresDefaultParams]) -> SevenNowStoresResponse: ...
    @overload
    def suggest(self, **params: Unpack[SevenNowSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[SevenNowSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[SevenNowSuggestDefaultParams]) -> SevenNowSuggestResponse: ...

class AsyncSevenNowClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncSevenNowClient: ...
    seven_now: _AsyncSevenNowGroup
    @overload
    async def catalog(self, **params: Unpack[SevenNowCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def catalog(self, **params: Unpack[SevenNowCatalogTextResponseParams]) -> str: ...
    @overload
    async def catalog(self, **params: Unpack[SevenNowCatalogDefaultParams]) -> SevenNowCatalogResponse: ...
    @overload
    async def categories(self, **params: Unpack[SevenNowCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[SevenNowCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[SevenNowCategoriesDefaultParams]) -> SevenNowCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[SevenNowCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[SevenNowCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[SevenNowCategoryDefaultParams]) -> SevenNowCategoryResponse: ...
    @overload
    async def combo(self, **params: Unpack[SevenNowComboStreamParams]) -> BinaryIO: ...
    @overload
    async def combo(self, **params: Unpack[SevenNowComboTextResponseParams]) -> str: ...
    @overload
    async def combo(self, **params: Unpack[SevenNowComboDefaultParams]) -> SevenNowComboResponse: ...
    @overload
    async def combos(self, **params: Unpack[SevenNowCombosStreamParams]) -> BinaryIO: ...
    @overload
    async def combos(self, **params: Unpack[SevenNowCombosTextResponseParams]) -> str: ...
    @overload
    async def combos(self, **params: Unpack[SevenNowCombosDefaultParams]) -> SevenNowCombosResponse: ...
    @overload
    async def deals(self, **params: Unpack[SevenNowDealsStreamParams]) -> BinaryIO: ...
    @overload
    async def deals(self, **params: Unpack[SevenNowDealsTextResponseParams]) -> str: ...
    @overload
    async def deals(self, **params: Unpack[SevenNowDealsDefaultParams]) -> SevenNowDealsResponse: ...
    @overload
    async def offers(self, **params: Unpack[SevenNowOffersStreamParams]) -> BinaryIO: ...
    @overload
    async def offers(self, **params: Unpack[SevenNowOffersTextResponseParams]) -> str: ...
    @overload
    async def offers(self, **params: Unpack[SevenNowOffersDefaultParams]) -> SevenNowOffersResponse: ...
    @overload
    async def popular(self, **params: Unpack[SevenNowPopularStreamParams]) -> BinaryIO: ...
    @overload
    async def popular(self, **params: Unpack[SevenNowPopularTextResponseParams]) -> str: ...
    @overload
    async def popular(self, **params: Unpack[SevenNowPopularDefaultParams]) -> SevenNowPopularResponse: ...
    @overload
    async def product(self, **params: Unpack[SevenNowProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[SevenNowProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[SevenNowProductDefaultParams]) -> SevenNowProductResponse: ...
    @overload
    async def promotion(self, **params: Unpack[SevenNowPromotionStreamParams]) -> BinaryIO: ...
    @overload
    async def promotion(self, **params: Unpack[SevenNowPromotionTextResponseParams]) -> str: ...
    @overload
    async def promotion(self, **params: Unpack[SevenNowPromotionDefaultParams]) -> SevenNowPromotionResponse: ...
    @overload
    async def search(self, **params: Unpack[SevenNowSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[SevenNowSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[SevenNowSearchDefaultParams]) -> SevenNowSearchResponse: ...
    @overload
    async def stores(self, **params: Unpack[SevenNowStoresStreamParams]) -> BinaryIO: ...
    @overload
    async def stores(self, **params: Unpack[SevenNowStoresTextResponseParams]) -> str: ...
    @overload
    async def stores(self, **params: Unpack[SevenNowStoresDefaultParams]) -> SevenNowStoresResponse: ...
    @overload
    async def suggest(self, **params: Unpack[SevenNowSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[SevenNowSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[SevenNowSuggestDefaultParams]) -> SevenNowSuggestResponse: ...

class _AsyncSevenNowGroup:
    @overload
    async def catalog(self, **params: Unpack[SevenNowCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def catalog(self, **params: Unpack[SevenNowCatalogTextResponseParams]) -> str: ...
    @overload
    async def catalog(self, **params: Unpack[SevenNowCatalogDefaultParams]) -> SevenNowCatalogResponse: ...
    @overload
    async def categories(self, **params: Unpack[SevenNowCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[SevenNowCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[SevenNowCategoriesDefaultParams]) -> SevenNowCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[SevenNowCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[SevenNowCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[SevenNowCategoryDefaultParams]) -> SevenNowCategoryResponse: ...
    @overload
    async def combo(self, **params: Unpack[SevenNowComboStreamParams]) -> BinaryIO: ...
    @overload
    async def combo(self, **params: Unpack[SevenNowComboTextResponseParams]) -> str: ...
    @overload
    async def combo(self, **params: Unpack[SevenNowComboDefaultParams]) -> SevenNowComboResponse: ...
    @overload
    async def combos(self, **params: Unpack[SevenNowCombosStreamParams]) -> BinaryIO: ...
    @overload
    async def combos(self, **params: Unpack[SevenNowCombosTextResponseParams]) -> str: ...
    @overload
    async def combos(self, **params: Unpack[SevenNowCombosDefaultParams]) -> SevenNowCombosResponse: ...
    @overload
    async def deals(self, **params: Unpack[SevenNowDealsStreamParams]) -> BinaryIO: ...
    @overload
    async def deals(self, **params: Unpack[SevenNowDealsTextResponseParams]) -> str: ...
    @overload
    async def deals(self, **params: Unpack[SevenNowDealsDefaultParams]) -> SevenNowDealsResponse: ...
    @overload
    async def offers(self, **params: Unpack[SevenNowOffersStreamParams]) -> BinaryIO: ...
    @overload
    async def offers(self, **params: Unpack[SevenNowOffersTextResponseParams]) -> str: ...
    @overload
    async def offers(self, **params: Unpack[SevenNowOffersDefaultParams]) -> SevenNowOffersResponse: ...
    @overload
    async def popular(self, **params: Unpack[SevenNowPopularStreamParams]) -> BinaryIO: ...
    @overload
    async def popular(self, **params: Unpack[SevenNowPopularTextResponseParams]) -> str: ...
    @overload
    async def popular(self, **params: Unpack[SevenNowPopularDefaultParams]) -> SevenNowPopularResponse: ...
    @overload
    async def product(self, **params: Unpack[SevenNowProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[SevenNowProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[SevenNowProductDefaultParams]) -> SevenNowProductResponse: ...
    @overload
    async def promotion(self, **params: Unpack[SevenNowPromotionStreamParams]) -> BinaryIO: ...
    @overload
    async def promotion(self, **params: Unpack[SevenNowPromotionTextResponseParams]) -> str: ...
    @overload
    async def promotion(self, **params: Unpack[SevenNowPromotionDefaultParams]) -> SevenNowPromotionResponse: ...
    @overload
    async def search(self, **params: Unpack[SevenNowSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[SevenNowSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[SevenNowSearchDefaultParams]) -> SevenNowSearchResponse: ...
    @overload
    async def stores(self, **params: Unpack[SevenNowStoresStreamParams]) -> BinaryIO: ...
    @overload
    async def stores(self, **params: Unpack[SevenNowStoresTextResponseParams]) -> str: ...
    @overload
    async def stores(self, **params: Unpack[SevenNowStoresDefaultParams]) -> SevenNowStoresResponse: ...
    @overload
    async def suggest(self, **params: Unpack[SevenNowSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[SevenNowSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[SevenNowSuggestDefaultParams]) -> SevenNowSuggestResponse: ...

SevenNowCatalogDefaultParams = TypedDict('SevenNowCatalogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowCatalogTextResponseParams = TypedDict('SevenNowCatalogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowCatalogStreamParams = TypedDict('SevenNowCatalogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowCategoriesDefaultParams = TypedDict('SevenNowCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

SevenNowCategoriesTextResponseParams = TypedDict('SevenNowCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

SevenNowCategoriesStreamParams = TypedDict('SevenNowCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

SevenNowCategoryDefaultParams = TypedDict('SevenNowCategoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'store_id': Required[str],
    'category_id': Required[str],
    'subcategory': NotRequired[str],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowCategoryTextResponseParams = TypedDict('SevenNowCategoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'store_id': Required[str],
    'category_id': Required[str],
    'subcategory': NotRequired[str],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowCategoryStreamParams = TypedDict('SevenNowCategoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'store_id': Required[str],
    'category_id': Required[str],
    'subcategory': NotRequired[str],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowComboDefaultParams = TypedDict('SevenNowComboDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'promo_id': Required[str],
    'store_id': Required[str],
}, total=False)

SevenNowComboTextResponseParams = TypedDict('SevenNowComboTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'promo_id': Required[str],
    'store_id': Required[str],
}, total=False)

SevenNowComboStreamParams = TypedDict('SevenNowComboStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'promo_id': Required[str],
    'store_id': Required[str],
}, total=False)

SevenNowCombosDefaultParams = TypedDict('SevenNowCombosDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

SevenNowCombosTextResponseParams = TypedDict('SevenNowCombosTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

SevenNowCombosStreamParams = TypedDict('SevenNowCombosStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

SevenNowDealsDefaultParams = TypedDict('SevenNowDealsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowDealsTextResponseParams = TypedDict('SevenNowDealsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowDealsStreamParams = TypedDict('SevenNowDealsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowOffersDefaultParams = TypedDict('SevenNowOffersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

SevenNowOffersTextResponseParams = TypedDict('SevenNowOffersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

SevenNowOffersStreamParams = TypedDict('SevenNowOffersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'store_id': Required[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

SevenNowPopularDefaultParams = TypedDict('SevenNowPopularDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'store_id': NotRequired[str],
    'vertical': NotRequired[Literal['convenience', 'restaurant', 'global']],
}, total=False)

SevenNowPopularTextResponseParams = TypedDict('SevenNowPopularTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'store_id': NotRequired[str],
    'vertical': NotRequired[Literal['convenience', 'restaurant', 'global']],
}, total=False)

SevenNowPopularStreamParams = TypedDict('SevenNowPopularStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'store_id': NotRequired[str],
    'vertical': NotRequired[Literal['convenience', 'restaurant', 'global']],
}, total=False)

SevenNowProductDefaultParams = TypedDict('SevenNowProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'product_id': Required[str],
    'store_id': NotRequired[str],
}, total=False)

SevenNowProductTextResponseParams = TypedDict('SevenNowProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'product_id': Required[str],
    'store_id': NotRequired[str],
}, total=False)

SevenNowProductStreamParams = TypedDict('SevenNowProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'product_id': Required[str],
    'store_id': NotRequired[str],
}, total=False)

SevenNowPromotionDefaultParams = TypedDict('SevenNowPromotionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'promo_id': Required[str],
    'store_id': Required[str],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowPromotionTextResponseParams = TypedDict('SevenNowPromotionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'promo_id': Required[str],
    'store_id': Required[str],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowPromotionStreamParams = TypedDict('SevenNowPromotionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'promo_id': Required[str],
    'store_id': Required[str],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowSearchDefaultParams = TypedDict('SevenNowSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'store_id': Required[str],
    'q': Required[str],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowSearchTextResponseParams = TypedDict('SevenNowSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'store_id': Required[str],
    'q': Required[str],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowSearchStreamParams = TypedDict('SevenNowSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'store_id': Required[str],
    'q': Required[str],
    'skip': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SevenNowStoresDefaultParams = TypedDict('SevenNowStoresDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'address': Required[str],
}, total=False)

SevenNowStoresTextResponseParams = TypedDict('SevenNowStoresTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'address': Required[str],
}, total=False)

SevenNowStoresStreamParams = TypedDict('SevenNowStoresStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'address': Required[str],
}, total=False)

SevenNowSuggestDefaultParams = TypedDict('SevenNowSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'vertical': NotRequired[Literal['convenience', 'restaurant', 'global']],
}, total=False)

SevenNowSuggestTextResponseParams = TypedDict('SevenNowSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'vertical': NotRequired[Literal['convenience', 'restaurant', 'global']],
}, total=False)

SevenNowSuggestStreamParams = TypedDict('SevenNowSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'vertical': NotRequired[Literal['convenience', 'restaurant', 'global']],
}, total=False)

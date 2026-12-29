# Crawlora 7NOW JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `13`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sevenNow | `sevenNow.catalog` | `7now-catalog` | `GET /7now/catalog` | `store_id` (query string required)<br>`lat` (query number)<br>`lon` (query number)<br>`skip` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `SevenNowCatalogResponse` |  |
| sevenNow | `sevenNow.categories` | `7now-categories` | `GET /7now/categories` | `store_id` (query string required)<br>`lat` (query number)<br>`lon` (query number) | `ApiKeyAuth` | `SevenNowCategoriesResponse` |  |
| sevenNow | `sevenNow.category` | `7now-category` | `GET /7now/category` | `store_id` (query string required)<br>`category_id` (query string required)<br>`subcategory` (query string)<br>`skip` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `SevenNowCategoryResponse` |  |
| sevenNow | `sevenNow.combo` | `7now-combo` | `GET /7now/combo` | `promo_id` (query string required)<br>`store_id` (query string required) | `ApiKeyAuth` | `SevenNowComboResponse` |  |
| sevenNow | `sevenNow.combos` | `7now-combos` | `GET /7now/combos` | `store_id` (query string required)<br>`lat` (query number)<br>`lon` (query number) | `ApiKeyAuth` | `SevenNowCombosResponse` |  |
| sevenNow | `sevenNow.deals` | `7now-deals` | `GET /7now/deals` | `store_id` (query string required)<br>`lat` (query number)<br>`lon` (query number)<br>`skip` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `SevenNowDealsResponse` |  |
| sevenNow | `sevenNow.offers` | `7now-offers` | `GET /7now/offers` | `store_id` (query string required)<br>`lat` (query number)<br>`lon` (query number) | `ApiKeyAuth` | `SevenNowOffersResponse` |  |
| sevenNow | `sevenNow.popular` | `7now-popular` | `GET /7now/popular` | `store_id` (query string)<br>`vertical` (query "convenience" \| "restaurant" \| "global") | `ApiKeyAuth` | `SevenNowPopularResponse` |  |
| sevenNow | `sevenNow.product` | `7now-product` | `GET /7now/product` | `product_id` (query string required)<br>`store_id` (query string) | `ApiKeyAuth` | `SevenNowProductResponse` |  |
| sevenNow | `sevenNow.promotion` | `7now-promotion` | `GET /7now/promotion` | `promo_id` (query string required)<br>`store_id` (query string required)<br>`skip` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `SevenNowPromotionResponse` |  |
| sevenNow | `sevenNow.search` | `7now-search` | `GET /7now/search` | `store_id` (query string required)<br>`q` (query string required)<br>`skip` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `SevenNowSearchResponse` |  |
| sevenNow | `sevenNow.stores` | `7now-stores` | `GET /7now/stores` | `address` (query string required) | `ApiKeyAuth` | `SevenNowStoresResponse` |  |
| sevenNow | `sevenNow.suggest` | `7now-suggest` | `GET /7now/suggest` | `q` (query string required)<br>`vertical` (query "convenience" \| "restaurant" \| "global") | `ApiKeyAuth` | `SevenNowSuggestResponse` |  |

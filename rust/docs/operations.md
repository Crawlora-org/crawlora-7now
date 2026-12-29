# Crawlora 7NOW Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `13`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| seven_now | `seven_now.catalog` | `7now-catalog` | `GET /7now/catalog` | `store_id` (query String required)<br>`lat` (query f64)<br>`lon` (query f64)<br>`skip` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `SevenNowCatalogResponse` |  |
| seven_now | `seven_now.categories` | `7now-categories` | `GET /7now/categories` | `store_id` (query String required)<br>`lat` (query f64)<br>`lon` (query f64) | `ApiKeyAuth` | `SevenNowCategoriesResponse` |  |
| seven_now | `seven_now.category` | `7now-category` | `GET /7now/category` | `store_id` (query String required)<br>`category_id` (query String required)<br>`subcategory` (query String)<br>`skip` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `SevenNowCategoryResponse` |  |
| seven_now | `seven_now.combo` | `7now-combo` | `GET /7now/combo` | `promo_id` (query String required)<br>`store_id` (query String required) | `ApiKeyAuth` | `SevenNowComboResponse` |  |
| seven_now | `seven_now.combos` | `7now-combos` | `GET /7now/combos` | `store_id` (query String required)<br>`lat` (query f64)<br>`lon` (query f64) | `ApiKeyAuth` | `SevenNowCombosResponse` |  |
| seven_now | `seven_now.deals` | `7now-deals` | `GET /7now/deals` | `store_id` (query String required)<br>`lat` (query f64)<br>`lon` (query f64)<br>`skip` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `SevenNowDealsResponse` |  |
| seven_now | `seven_now.offers` | `7now-offers` | `GET /7now/offers` | `store_id` (query String required)<br>`lat` (query f64)<br>`lon` (query f64) | `ApiKeyAuth` | `SevenNowOffersResponse` |  |
| seven_now | `seven_now.popular` | `7now-popular` | `GET /7now/popular` | `store_id` (query String)<br>`vertical` (query String enum{convenience, restaurant, global}) | `ApiKeyAuth` | `SevenNowPopularResponse` |  |
| seven_now | `seven_now.product` | `7now-product` | `GET /7now/product` | `product_id` (query String required)<br>`store_id` (query String) | `ApiKeyAuth` | `SevenNowProductResponse` |  |
| seven_now | `seven_now.promotion` | `7now-promotion` | `GET /7now/promotion` | `promo_id` (query String required)<br>`store_id` (query String required)<br>`skip` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `SevenNowPromotionResponse` |  |
| seven_now | `seven_now.search` | `7now-search` | `GET /7now/search` | `store_id` (query String required)<br>`q` (query String required)<br>`skip` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `SevenNowSearchResponse` |  |
| seven_now | `seven_now.stores` | `7now-stores` | `GET /7now/stores` | `address` (query String required) | `ApiKeyAuth` | `SevenNowStoresResponse` |  |
| seven_now | `seven_now.suggest` | `7now-suggest` | `GET /7now/suggest` | `q` (query String required)<br>`vertical` (query String enum{convenience, restaurant, global}) | `ApiKeyAuth` | `SevenNowSuggestResponse` |  |

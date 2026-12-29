# 7NOW API endpoint reference and client usage

This reference lists all 13 public 7NOW API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/7now`, `crawlora-7now`, and `crawlora-7now` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape 7NOW locally; Crawlora is independent from and not endorsed by 7NOW or its owners.

The package tracks the public API contract revision `sha256:8332e9d93766deb6a106b9cb0781c26b0a582d55fb1d5ff090f6f8b780d911d8` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `7now`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `catalog` | `catalog` | `seven_now.catalog` | `GET /7now/catalog` | `store_id` (query, required), `lat` (query, optional), `lon` (query, optional), `skip` (query, optional), `limit` (query, optional) | Get one 7NOW store's live product catalog |
| `categories` | `categories` | `seven_now.categories` | `GET /7now/categories` | `store_id` (query, required), `lat` (query, optional), `lon` (query, optional) | List every category id one 7NOW store accepts |
| `category` | `category` | `seven_now.category` | `GET /7now/category` | `store_id` (query, required), `category_id` (query, required), `subcategory` (query, optional), `skip` (query, optional), `limit` (query, optional) | Browse one 7NOW store's category by subcategory |
| `combo` | `combo` | `seven_now.combo` | `GET /7now/combo` | `promo_id` (query, required), `store_id` (query, required) | Get one 7NOW bundle deal's pick-from groups |
| `combos` | `combos` | `seven_now.combos` | `GET /7now/combos` | `store_id` (query, required), `lat` (query, optional), `lon` (query, optional) | List a 7NOW store's bundle deals |
| `deals` | `deals` | `seven_now.deals` | `GET /7now/deals` | `store_id` (query, required), `lat` (query, optional), `lon` (query, optional), `skip` (query, optional), `limit` (query, optional) | List every discounted item in one 7NOW store |
| `offers` | `offers` | `seven_now.offers` | `GET /7now/offers` | `store_id` (query, required), `lat` (query, optional), `lon` (query, optional) | List a 7NOW store's advertised promotional campaigns |
| `popular` | `popular` | `seven_now.popular` | `GET /7now/popular` | `store_id` (query, optional), `vertical` (query, optional; values: `convenience`, `restaurant`, `global`) | Get 7NOW trending search terms |
| `product` | `product` | `seven_now.product` | `GET /7now/product` | `product_id` (query, required), `store_id` (query, optional) | Get one 7NOW product's full reference record |
| `promotion` | `promotion` | `seven_now.promotion` | `GET /7now/promotion` | `promo_id` (query, required), `store_id` (query, required), `skip` (query, optional), `limit` (query, optional) | List every item one 7NOW promotion covers |
| `search` | `search` | `seven_now.search` | `GET /7now/search` | `store_id` (query, required), `q` (query, required), `skip` (query, optional), `limit` (query, optional) | Search one 7NOW store's products |
| `stores` | `stores` | `seven_now.stores` | `GET /7now/stores` | `address` (query, required) | Find 7NOW delivery stores near an address |
| `suggest` | `suggest` | `seven_now.suggest` | `GET /7now/suggest` | `q` (query, required), `vertical` (query, optional; values: `convenience`, `restaurant`, `global`) | Get 7NOW search-term suggestions |

## Client forms

- JavaScript: import `SevenNowClient` (also exported as `Client`) from `@crawlora-org/7now`; use `new SevenNowClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `SevenNowClient` (also exported as `Client`) from `crawlora_7now`; use `with SevenNowClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncSevenNowClient`, used with `async with` and `await`.
- Rust: add `crawlora-7now` with Cargo; import `Client` and the generated operation parameter struct, then call `client.seven_now.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-7now/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.

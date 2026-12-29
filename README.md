# 7NOW clients for Crawlora

Official Crawlora client packages for the hosted 7NOW API. Access 13 API endpoints covering store discovery, product catalogs, category and keyword search, deals, and availability from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape 7NOW locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by 7NOW or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/7now`](javascript/README.md)
- Python: [`crawlora-7now`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-7now`](go.mod)
- Ruby: [`crawlora-7now`](ruby/README.md)
- Java: [`net.crawlora:crawlora-7now:0.1.0`](java/README.md)
- PHP: [`crawlora/7now`](php/README.md)
- Rust: [`crawlora-7now`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 13 selected public 7NOW API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/7now/catalog` | `7now-catalog` | Get one 7NOW store's live product catalog |
| `GET` | `/7now/categories` | `7now-categories` | List every category id one 7NOW store accepts |
| `GET` | `/7now/category` | `7now-category` | Browse one 7NOW store's category by subcategory |
| `GET` | `/7now/combo` | `7now-combo` | Get one 7NOW bundle deal's pick-from groups |
| `GET` | `/7now/combos` | `7now-combos` | List a 7NOW store's bundle deals |
| `GET` | `/7now/deals` | `7now-deals` | List every discounted item in one 7NOW store |
| `GET` | `/7now/offers` | `7now-offers` | List a 7NOW store's advertised promotional campaigns |
| `GET` | `/7now/popular` | `7now-popular` | Get 7NOW trending search terms |
| `GET` | `/7now/product` | `7now-product` | Get one 7NOW product's full reference record |
| `GET` | `/7now/promotion` | `7now-promotion` | List every item one 7NOW promotion covers |
| `GET` | `/7now/search` | `7now-search` | Search one 7NOW store's products |
| `GET` | `/7now/stores` | `7now-stores` | Find 7NOW delivery stores near an address |
| `GET` | `/7now/suggest` | `7now-suggest` | Get 7NOW search-term suggestions |

## License

MIT. See [LICENSE](LICENSE).

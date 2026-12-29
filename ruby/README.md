# Crawlora 7NOW API client for Ruby (`crawlora-7now`)

This Ruby gem calls Crawlora's hosted 7NOW API at `https://api.crawlora.net/api/v1`. It exposes 13 endpoints covering store discovery, product catalogs, category and keyword search, deals, and availability; it does not call or scrape 7NOW directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-ruby-pricing)

## Install

```ruby
gem "crawlora-7now"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/7now"

client = Crawlora::SevenNow::Client.new
result = client.request("7now-stores", JSON.parse("{\"address\": \"350 5th Ave, New York, NY\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 13 API operations.

```ruby
client = Crawlora::SevenNow::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported 7NOW API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-7now/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-7now) for account setup, the API operation reference, and release history.

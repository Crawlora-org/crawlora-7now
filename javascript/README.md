# @crawlora-org/7now — 7NOW API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted 7NOW API.
It exposes 13 API endpoints for store discovery, product catalogs, category and keyword search, deals, and availability through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-javascript-homepage). It does not run a browser or scrape 7NOW locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by 7NOW or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-javascript-pricing)

## Install

```sh
npm install @crawlora-org/7now
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { SevenNowClient } from "@crawlora-org/7now";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SevenNowClient({ apiKey });
const result1 = await client.stores({ address: "350 5th Ave, New York, NY" });
console.log(result1);
const result2 = await client.search({ store_id: "39226", q: "pizza" });
console.log(result2);
```

The client also exports `Client` as an alias for `SevenNowClient`. Operation
methods are available directly in camelCase and through the `7now`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-7now/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-7now/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported 7NOW API endpoints

This package exposes each route below as a direct method and through the `7now` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-7now/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.

# Crawlora 7NOW API client for Java

The official Java client for Crawlora's hosted 7NOW API. It exposes 13 endpoints covering store discovery, product catalogs, category and keyword search, deals, and availability. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-7now</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-java-console) to get an API key.

```java
import net.crawlora.sevennow.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.stores(Map.ofEntries(Map.entry("address", "350 5th Ave, New York, NY")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported 7NOW API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-7now/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-7now)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-java-api-docs)

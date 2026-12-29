import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class SevenNowClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-7now-js/0.1.0" });
    this["catalog"] = (...args) => this.request("7now-catalog", ...args);
    this["categories"] = (...args) => this.request("7now-categories", ...args);
    this["category"] = (...args) => this.request("7now-category", ...args);
    this["combo"] = (...args) => this.request("7now-combo", ...args);
    this["combos"] = (...args) => this.request("7now-combos", ...args);
    this["deals"] = (...args) => this.request("7now-deals", ...args);
    this["offers"] = (...args) => this.request("7now-offers", ...args);
    this["popular"] = (...args) => this.request("7now-popular", ...args);
    this["product"] = (...args) => this.request("7now-product", ...args);
    this["promotion"] = (...args) => this.request("7now-promotion", ...args);
    this["search"] = (...args) => this.request("7now-search", ...args);
    this["stores"] = (...args) => this.request("7now-stores", ...args);
    this["suggest"] = (...args) => this.request("7now-suggest", ...args);
  }
}

export { SevenNowClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default SevenNowClient;

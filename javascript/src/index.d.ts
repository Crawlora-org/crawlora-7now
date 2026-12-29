import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class SevenNowClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  catalog(params: OperationParamsMap["7now-catalog"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params: OperationParamsMap["7now-categories"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  category(params: OperationParamsMap["7now-category"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  combo(params: OperationParamsMap["7now-combo"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  combos(params: OperationParamsMap["7now-combos"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  deals(params: OperationParamsMap["7now-deals"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  offers(params: OperationParamsMap["7now-offers"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  popular(params?: OperationParamsMap["7now-popular"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  product(params: OperationParamsMap["7now-product"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  promotion(params: OperationParamsMap["7now-promotion"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["7now-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  stores(params: OperationParamsMap["7now-stores"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  suggest(params: OperationParamsMap["7now-suggest"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  catalog(params: OperationParamsMap["7now-catalog"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params: OperationParamsMap["7now-categories"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  category(params: OperationParamsMap["7now-category"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  combo(params: OperationParamsMap["7now-combo"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  combos(params: OperationParamsMap["7now-combos"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  deals(params: OperationParamsMap["7now-deals"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  offers(params: OperationParamsMap["7now-offers"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  popular(params?: OperationParamsMap["7now-popular"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  product(params: OperationParamsMap["7now-product"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  promotion(params: OperationParamsMap["7now-promotion"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["7now-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  stores(params: OperationParamsMap["7now-stores"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  suggest(params: OperationParamsMap["7now-suggest"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  catalog(...args: OperationRequestArgs<"7now-catalog">): Promise<OperationResponseMap["7now-catalog"]>;
  categories(...args: OperationRequestArgs<"7now-categories">): Promise<OperationResponseMap["7now-categories"]>;
  category(...args: OperationRequestArgs<"7now-category">): Promise<OperationResponseMap["7now-category"]>;
  combo(...args: OperationRequestArgs<"7now-combo">): Promise<OperationResponseMap["7now-combo"]>;
  combos(...args: OperationRequestArgs<"7now-combos">): Promise<OperationResponseMap["7now-combos"]>;
  deals(...args: OperationRequestArgs<"7now-deals">): Promise<OperationResponseMap["7now-deals"]>;
  offers(...args: OperationRequestArgs<"7now-offers">): Promise<OperationResponseMap["7now-offers"]>;
  popular(...args: OperationRequestArgs<"7now-popular">): Promise<OperationResponseMap["7now-popular"]>;
  product(...args: OperationRequestArgs<"7now-product">): Promise<OperationResponseMap["7now-product"]>;
  promotion(...args: OperationRequestArgs<"7now-promotion">): Promise<OperationResponseMap["7now-promotion"]>;
  search(...args: OperationRequestArgs<"7now-search">): Promise<OperationResponseMap["7now-search"]>;
  stores(...args: OperationRequestArgs<"7now-stores">): Promise<OperationResponseMap["7now-stores"]>;
  suggest(...args: OperationRequestArgs<"7now-suggest">): Promise<OperationResponseMap["7now-suggest"]>;
}
export { SevenNowClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default SevenNowClient;

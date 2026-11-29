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

export class KlookClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  activity(params: OperationParamsMap["klook-activity"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  attractionsCategories(params?: OperationParamsMap["klook-attractions-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  attractionsDestinations(params?: OperationParamsMap["klook-attractions-destinations"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  attractionsHighlights(params?: OperationParamsMap["klook-attractions-highlights"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  attractionsSearch(params?: OperationParamsMap["klook-attractions-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  attractionsSuggest(params: OperationParamsMap["klook-attractions-suggest"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["klook-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cities(params?: OperationParamsMap["klook-cities"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  destinations(params?: OperationParamsMap["klook-destinations"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  hot(params?: OperationParamsMap["klook-hot"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  interests(params?: OperationParamsMap["klook-interests"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  recommendations(params?: OperationParamsMap["klook-recommendations"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  reviews(params: OperationParamsMap["klook-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params?: OperationParamsMap["klook-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  searchFilters(params?: OperationParamsMap["klook-search-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  searchHotKeywords(params?: OperationParamsMap["klook-search-hot-keywords"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  searchUnified(params: OperationParamsMap["klook-search-unified"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  suggest(params: OperationParamsMap["klook-suggest"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  verticals(params?: OperationParamsMap["klook-verticals"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  activity(params: OperationParamsMap["klook-activity"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  attractionsCategories(params?: OperationParamsMap["klook-attractions-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  attractionsDestinations(params?: OperationParamsMap["klook-attractions-destinations"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  attractionsHighlights(params?: OperationParamsMap["klook-attractions-highlights"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  attractionsSearch(params?: OperationParamsMap["klook-attractions-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  attractionsSuggest(params: OperationParamsMap["klook-attractions-suggest"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["klook-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cities(params?: OperationParamsMap["klook-cities"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  destinations(params?: OperationParamsMap["klook-destinations"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  hot(params?: OperationParamsMap["klook-hot"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  interests(params?: OperationParamsMap["klook-interests"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  recommendations(params?: OperationParamsMap["klook-recommendations"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  reviews(params: OperationParamsMap["klook-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params?: OperationParamsMap["klook-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  searchFilters(params?: OperationParamsMap["klook-search-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  searchHotKeywords(params?: OperationParamsMap["klook-search-hot-keywords"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  searchUnified(params: OperationParamsMap["klook-search-unified"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  suggest(params: OperationParamsMap["klook-suggest"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  verticals(params?: OperationParamsMap["klook-verticals"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  activity(...args: OperationRequestArgs<"klook-activity">): Promise<OperationResponseMap["klook-activity"]>;
  attractionsCategories(...args: OperationRequestArgs<"klook-attractions-categories">): Promise<OperationResponseMap["klook-attractions-categories"]>;
  attractionsDestinations(...args: OperationRequestArgs<"klook-attractions-destinations">): Promise<OperationResponseMap["klook-attractions-destinations"]>;
  attractionsHighlights(...args: OperationRequestArgs<"klook-attractions-highlights">): Promise<OperationResponseMap["klook-attractions-highlights"]>;
  attractionsSearch(...args: OperationRequestArgs<"klook-attractions-search">): Promise<OperationResponseMap["klook-attractions-search"]>;
  attractionsSuggest(...args: OperationRequestArgs<"klook-attractions-suggest">): Promise<OperationResponseMap["klook-attractions-suggest"]>;
  categories(...args: OperationRequestArgs<"klook-categories">): Promise<OperationResponseMap["klook-categories"]>;
  cities(...args: OperationRequestArgs<"klook-cities">): Promise<OperationResponseMap["klook-cities"]>;
  destinations(...args: OperationRequestArgs<"klook-destinations">): Promise<OperationResponseMap["klook-destinations"]>;
  hot(...args: OperationRequestArgs<"klook-hot">): Promise<OperationResponseMap["klook-hot"]>;
  interests(...args: OperationRequestArgs<"klook-interests">): Promise<OperationResponseMap["klook-interests"]>;
  recommendations(...args: OperationRequestArgs<"klook-recommendations">): Promise<OperationResponseMap["klook-recommendations"]>;
  reviews(...args: OperationRequestArgs<"klook-reviews">): Promise<OperationResponseMap["klook-reviews"]>;
  search(...args: OperationRequestArgs<"klook-search">): Promise<OperationResponseMap["klook-search"]>;
  searchFilters(...args: OperationRequestArgs<"klook-search-filters">): Promise<OperationResponseMap["klook-search-filters"]>;
  searchHotKeywords(...args: OperationRequestArgs<"klook-search-hot-keywords">): Promise<OperationResponseMap["klook-search-hot-keywords"]>;
  searchUnified(...args: OperationRequestArgs<"klook-search-unified">): Promise<OperationResponseMap["klook-search-unified"]>;
  suggest(...args: OperationRequestArgs<"klook-suggest">): Promise<OperationResponseMap["klook-suggest"]>;
  verticals(...args: OperationRequestArgs<"klook-verticals">): Promise<OperationResponseMap["klook-verticals"]>;
}
export { KlookClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default KlookClient;

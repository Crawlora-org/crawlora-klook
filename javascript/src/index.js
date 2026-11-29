import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class KlookClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-klook-js/0.2.0" });
    this["activity"] = (...args) => this.request("klook-activity", ...args);
    this["attractionsCategories"] = (...args) => this.request("klook-attractions-categories", ...args);
    this["attractionsDestinations"] = (...args) => this.request("klook-attractions-destinations", ...args);
    this["attractionsHighlights"] = (...args) => this.request("klook-attractions-highlights", ...args);
    this["attractionsSearch"] = (...args) => this.request("klook-attractions-search", ...args);
    this["attractionsSuggest"] = (...args) => this.request("klook-attractions-suggest", ...args);
    this["categories"] = (...args) => this.request("klook-categories", ...args);
    this["cities"] = (...args) => this.request("klook-cities", ...args);
    this["destinations"] = (...args) => this.request("klook-destinations", ...args);
    this["hot"] = (...args) => this.request("klook-hot", ...args);
    this["interests"] = (...args) => this.request("klook-interests", ...args);
    this["recommendations"] = (...args) => this.request("klook-recommendations", ...args);
    this["reviews"] = (...args) => this.request("klook-reviews", ...args);
    this["search"] = (...args) => this.request("klook-search", ...args);
    this["searchFilters"] = (...args) => this.request("klook-search-filters", ...args);
    this["searchHotKeywords"] = (...args) => this.request("klook-search-hot-keywords", ...args);
    this["searchUnified"] = (...args) => this.request("klook-search-unified", ...args);
    this["suggest"] = (...args) => this.request("klook-suggest", ...args);
    this["verticals"] = (...args) => this.request("klook-verticals", ...args);
  }
}

export { KlookClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.2.0";
export default KlookClient;

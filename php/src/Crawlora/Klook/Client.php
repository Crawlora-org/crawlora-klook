<?php

declare(strict_types=1);

namespace Crawlora\Klook;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'klook';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 19;
    public const OPERATION_IDS = ["klook-activity", "klook-attractions-categories", "klook-attractions-destinations", "klook-attractions-highlights", "klook-attractions-search", "klook-attractions-suggest", "klook-categories", "klook-cities", "klook-destinations", "klook-hot", "klook-interests", "klook-recommendations", "klook-reviews", "klook-search", "klook-search-filters", "klook-search-hot-keywords", "klook-search-unified", "klook-suggest", "klook-verticals"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"klook-activity": {"bodyParam": null, "bodyRequired": false, "id": "klook-activity", "method": "GET", "params": [{"description": "Klook activity id from /klook/search", "in": "path", "name": "activity_id", "required": true, "type": "integer", "x-example": 4099}], "path": "/klook/activities/{activity_id}", "pathParams": ["activity_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "klook-attractions-categories": {"bodyParam": null, "bodyRequired": false, "id": "klook-attractions-categories", "method": "GET", "params": [], "path": "/klook/attractions/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "klook-attractions-destinations": {"bodyParam": null, "bodyRequired": false, "id": "klook-attractions-destinations", "method": "GET", "params": [{"description": "Klook city id; adds nearby cities and scopes the hot-city list", "in": "query", "name": "city_id", "type": "integer", "x-example": 28}, {"description": "Klook destination-country id from /klook/destinations; adds the hot-city list", "in": "query", "name": "country_id", "type": "integer", "x-example": 12}], "path": "/klook/attractions/destinations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "type": "integer"}, {"in": "query", "name": "country_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-attractions-highlights": {"bodyParam": null, "bodyRequired": false, "id": "klook-attractions-highlights", "method": "GET", "params": [{"description": "Klook city id; required when type is city", "in": "query", "name": "city_id", "type": "integer", "x-example": 28}, {"description": "Klook country id; required when type is country", "in": "query", "name": "country_id", "type": "integer", "x-example": 12}, {"default": "city", "description": "Highlight scope", "enum": ["city", "country"], "in": "query", "name": "type", "type": "string"}], "path": "/klook/attractions/highlights", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "type": "integer"}, {"in": "query", "name": "country_id", "type": "integer"}, {"enum": ["city", "country"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "klook-attractions-search": {"bodyParam": null, "bodyRequired": false, "id": "klook-attractions-search", "method": "GET", "params": [{"description": "Klook city id from /klook/destinations; omit to browse globally", "in": "query", "name": "city_id", "type": "integer", "x-example": 28}, {"description": "Klook attraction category id from /klook/attractions/categories", "in": "query", "name": "category_id", "type": "integer", "x-example": 3}, {"default": "recommended", "description": "Result ordering", "enum": ["recommended", "bestselling", "top_rated", "price_low_to_high", "newest"], "in": "query", "name": "sort", "type": "string"}, {"description": "Minimum price in the response currency; requires price_max", "in": "query", "name": "price_min", "type": "integer", "x-example": 0}, {"description": "Maximum price in the response currency; requires price_min", "in": "query", "name": "price_max", "type": "integer", "x-example": 300}, {"description": "Guided-language tag id, e.g. 3029 (English guided)", "in": "query", "name": "service_lang_tag", "type": "integer", "x-example": 3029}, {"description": "Duration tag id, e.g. 7959 (0-3 hours)", "in": "query", "name": "duration_tag", "type": "integer", "x-example": 7959}, {"description": "Other-filter tag id, e.g. 3013 (Free cancellation)", "in": "query", "name": "other_filters_tag", "type": "integer", "x-example": 3013}, {"default": 1, "description": "1-based result page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"default": 20, "description": "Results per page, 1-50", "in": "query", "name": "per_page", "type": "integer", "x-example": 20}], "path": "/klook/attractions/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "type": "integer"}, {"in": "query", "name": "category_id", "type": "integer"}, {"enum": ["recommended", "bestselling", "top_rated", "price_low_to_high", "newest"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "price_min", "type": "integer"}, {"in": "query", "name": "price_max", "type": "integer"}, {"in": "query", "name": "service_lang_tag", "type": "integer"}, {"in": "query", "name": "duration_tag", "type": "integer"}, {"in": "query", "name": "other_filters_tag", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-attractions-suggest": {"bodyParam": null, "bodyRequired": false, "id": "klook-attractions-suggest", "method": "GET", "params": [{"description": "Text to complete, 2-80 characters", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "hong"}, {"default": 10, "description": "Maximum activities to return, 1-20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/klook/attractions/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-categories": {"bodyParam": null, "bodyRequired": false, "id": "klook-categories", "method": "GET", "params": [], "path": "/klook/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "klook-cities": {"bodyParam": null, "bodyRequired": false, "id": "klook-cities", "method": "GET", "params": [{"default": "city", "description": "Inventory to list", "enum": ["city", "country"], "in": "query", "name": "scope", "type": "string"}, {"description": "Case-insensitive slug substring or exact id; at most 80 characters", "in": "query", "name": "query", "type": "string", "x-example": "tokyo"}, {"default": 1, "description": "1-based page of the filtered inventory", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"default": 100, "description": "Entries per page, 1-500", "in": "query", "name": "per_page", "type": "integer", "x-example": 100}], "path": "/klook/cities", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["city", "country"], "in": "query", "name": "scope", "type": "string"}, {"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-destinations": {"bodyParam": null, "bodyRequired": false, "id": "klook-destinations", "method": "GET", "params": [], "path": "/klook/destinations", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "klook-hot": {"bodyParam": null, "bodyRequired": false, "id": "klook-hot", "method": "GET", "params": [], "path": "/klook/hot", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "klook-interests": {"bodyParam": null, "bodyRequired": false, "id": "klook-interests", "method": "GET", "params": [], "path": "/klook/interests", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "klook-recommendations": {"bodyParam": null, "bodyRequired": false, "id": "klook-recommendations", "method": "GET", "params": [{"description": "Klook city id to scope the curated sections to", "in": "query", "name": "city_id", "type": "integer", "x-example": 28}], "path": "/klook/recommendations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-reviews": {"bodyParam": null, "bodyRequired": false, "id": "klook-reviews", "method": "GET", "params": [{"description": "Klook city id from /klook/destinations", "in": "query", "name": "city_id", "required": true, "type": "integer", "x-example": 28}, {"default": "experiences", "description": "Review feed to read", "enum": ["experiences", "attractions"], "in": "query", "name": "vertical", "type": "string"}], "path": "/klook/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "required": true, "type": "integer"}, {"enum": ["experiences", "attractions"], "in": "query", "name": "vertical", "type": "string"}], "security": ["ApiKeyAuth"]}, "klook-search": {"bodyParam": null, "bodyRequired": false, "id": "klook-search", "method": "GET", "params": [{"description": "Free-text activity search. At least one of query, city_id or category_id is required.", "in": "query", "name": "query", "type": "string", "x-example": "universal studios"}, {"description": "Klook city id from /klook/destinations or /klook/suggest", "in": "query", "name": "city_id", "type": "integer", "x-example": 28}, {"description": "Klook category id from /klook/categories", "in": "query", "name": "category_id", "type": "integer", "x-example": 9}, {"default": "recommended", "description": "Result ordering", "enum": ["recommended", "bestselling", "top_rated", "price_low_to_high", "newest"], "in": "query", "name": "sort", "type": "string"}, {"description": "Minimum price in the response currency; requires price_max", "in": "query", "name": "price_min", "type": "integer", "x-example": 0}, {"description": "Maximum price in the response currency; requires price_min", "in": "query", "name": "price_max", "type": "integer", "x-example": 500}, {"description": "Interest/topic id from /klook/search/filters; browse only, not with query", "in": "query", "name": "interest_tag", "type": "integer", "x-example": 49423}, {"description": "Guided-language id from /klook/search/filters", "in": "query", "name": "service_lang_tag", "type": "integer", "x-example": 3029}, {"description": "Duration-bucket id from /klook/search/filters", "in": "query", "name": "duration_tag", "type": "integer", "x-example": 7959}, {"description": "Service/feature id from /klook/search/filters", "in": "query", "name": "other_filters_tag", "type": "integer", "x-example": 3013}, {"default": 1, "description": "1-based result page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"default": 20, "description": "Results per page, 1-50", "in": "query", "name": "per_page", "type": "integer", "x-example": 20}], "path": "/klook/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "city_id", "type": "integer"}, {"in": "query", "name": "category_id", "type": "integer"}, {"enum": ["recommended", "bestselling", "top_rated", "price_low_to_high", "newest"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "price_min", "type": "integer"}, {"in": "query", "name": "price_max", "type": "integer"}, {"in": "query", "name": "interest_tag", "type": "integer"}, {"in": "query", "name": "service_lang_tag", "type": "integer"}, {"in": "query", "name": "duration_tag", "type": "integer"}, {"in": "query", "name": "other_filters_tag", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-search-filters": {"bodyParam": null, "bodyRequired": false, "id": "klook-search-filters", "method": "GET", "params": [{"default": "experiences", "description": "Product vertical whose filters to return", "enum": ["experiences", "attractions"], "in": "query", "name": "vertical", "type": "string"}, {"description": "Klook city id from /klook/destinations to scope the metadata", "in": "query", "name": "city_id", "type": "integer", "x-example": 28}, {"description": "Category id from /klook/categories (experiences) or /klook/attractions/categories (attractions) to scope the metadata", "in": "query", "name": "category_id", "type": "integer", "x-example": 3}], "path": "/klook/search/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["experiences", "attractions"], "in": "query", "name": "vertical", "type": "string"}, {"in": "query", "name": "city_id", "type": "integer"}, {"in": "query", "name": "category_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-search-hot-keywords": {"bodyParam": null, "bodyRequired": false, "id": "klook-search-hot-keywords", "method": "GET", "params": [{"description": "Klook city id from /klook/destinations or /klook/suggest to scope the start-page hot words; ignored when country_id is set", "in": "query", "name": "city_id", "type": "integer", "x-example": 28}, {"description": "Klook country id from /klook/destinations to read the destination-page hot words instead of the start-page set", "in": "query", "name": "country_id", "type": "integer", "x-example": 12}], "path": "/klook/search/hot-keywords", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "type": "integer"}, {"in": "query", "name": "country_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-search-unified": {"bodyParam": null, "bodyRequired": false, "id": "klook-search-unified", "method": "GET", "params": [{"description": "Partial text to suggest for, 1-80 characters", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "tokyo"}], "path": "/klook/search/unified", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "klook-suggest": {"bodyParam": null, "bodyRequired": false, "id": "klook-suggest", "method": "GET", "params": [{"description": "Text to complete, 2-80 characters", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "tokyo"}, {"default": 10, "description": "Maximum activities to return, 1-20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/klook/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-verticals": {"bodyParam": null, "bodyRequired": false, "id": "klook-verticals", "method": "GET", "params": [], "path": "/klook/verticals", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-klook-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function activity(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-activity", $params, $responseType);
    }
    public function attractions_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-attractions-categories", $params, $responseType);
    }
    public function attractions_destinations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-attractions-destinations", $params, $responseType);
    }
    public function attractions_highlights(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-attractions-highlights", $params, $responseType);
    }
    public function attractions_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-attractions-search", $params, $responseType);
    }
    public function attractions_suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-attractions-suggest", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-categories", $params, $responseType);
    }
    public function cities(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-cities", $params, $responseType);
    }
    public function destinations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-destinations", $params, $responseType);
    }
    public function hot(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-hot", $params, $responseType);
    }
    public function interests(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-interests", $params, $responseType);
    }
    public function recommendations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-recommendations", $params, $responseType);
    }
    public function reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-reviews", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-search", $params, $responseType);
    }
    public function search_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-search-filters", $params, $responseType);
    }
    public function search_hot_keywords(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-search-hot-keywords", $params, $responseType);
    }
    public function search_unified(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-search-unified", $params, $responseType);
    }
    public function suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-suggest", $params, $responseType);
    }
    public function verticals(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("klook-verticals", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}

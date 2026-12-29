<?php

declare(strict_types=1);

namespace Crawlora\SevenNow;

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

    public const PLATFORM = '7now';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 13;
    public const OPERATION_IDS = ["7now-catalog", "7now-categories", "7now-category", "7now-combo", "7now-combos", "7now-deals", "7now-offers", "7now-popular", "7now-product", "7now-promotion", "7now-search", "7now-stores", "7now-suggest"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"7now-catalog": {"bodyParam": null, "bodyRequired": false, "id": "7now-catalog", "method": "GET", "params": [{"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39226"}, {"description": "Accepted but inert -- store_id alone selects the store; responses are byte-identical with any value or none. Forwarded upstream for fidelity with 7now.com's own client.", "in": "query", "name": "lat", "type": "number", "x-example": 40.747508}, {"description": "Accepted but inert -- see lat.", "in": "query", "name": "lon", "type": "number", "x-example": -73.989099}, {"description": "Pagination offset, applied uniformly to every catalog section. Defaults to 0.", "in": "query", "name": "skip", "type": "integer", "x-example": 0}, {"description": "Max items returned per catalog section, 1-50. Defaults to 20.", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/7now/catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_id", "required": true, "type": "string"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}, {"in": "query", "name": "skip", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "7now-categories": {"bodyParam": null, "bodyRequired": false, "id": "7now-categories", "method": "GET", "params": [{"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39640"}, {"description": "Accepted but inert -- store_id alone selects the store; responses are byte-identical with any value or none. Forwarded upstream for fidelity with 7now.com's own client.", "in": "query", "name": "lat", "type": "number", "x-example": 40.712775}, {"description": "Accepted but inert -- see lat.", "in": "query", "name": "lon", "type": "number", "x-example": -74.005973}], "path": "/7now/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_id", "required": true, "type": "string"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}], "security": ["ApiKeyAuth"]}, "7now-category": {"bodyParam": null, "bodyRequired": false, "id": "7now-category", "method": "GET", "params": [{"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39226"}, {"description": "Category id, from GET /7now/categories -- either a department or a merchandising shelf.", "in": "query", "name": "category_id", "required": true, "type": "string", "x-example": "48423"}, {"description": "Restrict to one subcategory group by exact name (from a prior call's subcategories[].name).", "in": "query", "name": "subcategory", "type": "string", "x-example": "Pizza"}, {"description": "Pagination offset, applied uniformly to every subcategory group. Defaults to 0.", "in": "query", "name": "skip", "type": "integer", "x-example": 0}, {"description": "Max items returned per subcategory group, 1-50. Defaults to 20.", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/7now/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_id", "required": true, "type": "string"}, {"in": "query", "name": "category_id", "required": true, "type": "string"}, {"in": "query", "name": "subcategory", "type": "string"}, {"in": "query", "name": "skip", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "7now-combo": {"bodyParam": null, "bodyRequired": false, "id": "7now-combo", "method": "GET", "params": [{"description": "Promotion id, from GET /7now/combos' combos[].promo_id.", "in": "query", "name": "promo_id", "required": true, "type": "string", "x-example": "6a849a8fa1df2409010c719f"}, {"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39640"}], "path": "/7now/combo", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "promo_id", "required": true, "type": "string"}, {"in": "query", "name": "store_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "7now-combos": {"bodyParam": null, "bodyRequired": false, "id": "7now-combos", "method": "GET", "params": [{"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39640"}, {"description": "Accepted but inert -- store_id alone selects the store; responses are byte-identical with any value or none. Forwarded upstream for fidelity with 7now.com's own client.", "in": "query", "name": "lat", "type": "number", "x-example": 40.712775}, {"description": "Accepted but inert -- see lat.", "in": "query", "name": "lon", "type": "number", "x-example": -74.005973}], "path": "/7now/combos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_id", "required": true, "type": "string"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}], "security": ["ApiKeyAuth"]}, "7now-deals": {"bodyParam": null, "bodyRequired": false, "id": "7now-deals", "method": "GET", "params": [{"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39640"}, {"description": "Accepted but inert -- store_id alone selects the store; responses are byte-identical with any value or none. Forwarded upstream for fidelity with 7now.com's own client.", "in": "query", "name": "lat", "type": "number", "x-example": 40.712775}, {"description": "Accepted but inert -- see lat.", "in": "query", "name": "lon", "type": "number", "x-example": -74.005973}, {"description": "Pagination offset. Defaults to 0.", "in": "query", "name": "skip", "type": "integer", "x-example": 0}, {"description": "Max items returned, 1-100. Defaults to 20.", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/7now/deals", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_id", "required": true, "type": "string"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}, {"in": "query", "name": "skip", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "7now-offers": {"bodyParam": null, "bodyRequired": false, "id": "7now-offers", "method": "GET", "params": [{"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39640"}, {"description": "Accepted but inert -- store_id alone selects the store; responses are byte-identical with any value or none. Forwarded upstream for fidelity with 7now.com's own client.", "in": "query", "name": "lat", "type": "number", "x-example": 40.712775}, {"description": "Accepted but inert -- see lat.", "in": "query", "name": "lon", "type": "number", "x-example": -74.005973}], "path": "/7now/offers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_id", "required": true, "type": "string"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}], "security": ["ApiKeyAuth"]}, "7now-popular": {"bodyParam": null, "bodyRequired": false, "id": "7now-popular", "method": "GET", "params": [{"description": "7NOW store id, from GET /7now/stores. Selects that store's regional index within the chosen vertical; omit for the vertical-wide list. Ignored by the restaurant vertical.", "in": "query", "name": "store_id", "type": "string", "x-example": "39226"}, {"description": "Which trending index to read. One of: convenience, restaurant, global. Defaults to convenience.", "enum": ["convenience", "restaurant", "global"], "in": "query", "name": "vertical", "type": "string", "x-example": "convenience"}], "path": "/7now/popular", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_id", "type": "string"}, {"enum": ["convenience", "restaurant", "global"], "in": "query", "name": "vertical", "type": "string"}], "security": ["ApiKeyAuth"]}, "7now-product": {"bodyParam": null, "bodyRequired": false, "id": "7now-product", "method": "GET", "params": [{"description": "7NOW product id, from GET /7now/search, /7now/catalog or /7now/category.", "in": "query", "name": "product_id", "required": true, "type": "string", "x-example": "178322-2-6-2"}, {"description": "7NOW store id, from GET /7now/stores. Selects the store whose price, availability and promotions the record carries. Defaults to 39226.", "in": "query", "name": "store_id", "type": "string", "x-example": "39226"}], "path": "/7now/product", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_id", "required": true, "type": "string"}, {"in": "query", "name": "store_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "7now-promotion": {"bodyParam": null, "bodyRequired": false, "id": "7now-promotion", "method": "GET", "params": [{"description": "Promotion id, from GET /7now/deals' items[].promos[].id.", "in": "query", "name": "promo_id", "required": true, "type": "string", "x-example": "6a9746d488cc35e1bbff1584"}, {"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39640"}, {"description": "Pagination offset. Defaults to 0.", "in": "query", "name": "skip", "type": "integer", "x-example": 0}, {"description": "Max items returned, 1-100. Defaults to 20.", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/7now/promotion", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "promo_id", "required": true, "type": "string"}, {"in": "query", "name": "store_id", "required": true, "type": "string"}, {"in": "query", "name": "skip", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "7now-search": {"bodyParam": null, "bodyRequired": false, "id": "7now-search", "method": "GET", "params": [{"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39226"}, {"description": "Keyword search term.", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "pizza"}, {"description": "Pagination offset. Defaults to 0.", "in": "query", "name": "skip", "type": "integer", "x-example": 0}, {"description": "Max results returned, 1-50. Defaults to 20.", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/7now/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_id", "required": true, "type": "string"}, {"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "skip", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "7now-stores": {"bodyParam": null, "bodyRequired": false, "id": "7now-stores", "method": "GET", "params": [{"description": "Free-text delivery address, street, city and state, or postal code.", "in": "query", "name": "address", "required": true, "type": "string", "x-example": "350 5th Ave, New York, NY"}], "path": "/7now/stores", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "address", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "7now-suggest": {"bodyParam": null, "bodyRequired": false, "id": "7now-suggest", "method": "GET", "params": [{"description": "Partial search term, at least 3 characters.", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "chi"}, {"description": "Which search index to complete against. One of: convenience, restaurant, global. Defaults to convenience.", "enum": ["convenience", "restaurant", "global"], "in": "query", "name": "vertical", "type": "string", "x-example": "convenience"}], "path": "/7now/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["convenience", "restaurant", "global"], "in": "query", "name": "vertical", "type": "string"}], "security": ["ApiKeyAuth"]}}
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
            'User-Agent: crawlora-7now-php/0.1.0',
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

    public function catalog(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("7now-catalog", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("7now-categories", $params, $responseType);
    }
    public function category(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("7now-category", $params, $responseType);
    }
    public function combo(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("7now-combo", $params, $responseType);
    }
    public function combos(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("7now-combos", $params, $responseType);
    }
    public function deals(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("7now-deals", $params, $responseType);
    }
    public function offers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("7now-offers", $params, $responseType);
    }
    public function popular(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("7now-popular", $params, $responseType);
    }
    public function product(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("7now-product", $params, $responseType);
    }
    public function promotion(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("7now-promotion", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("7now-search", $params, $responseType);
    }
    public function stores(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("7now-stores", $params, $responseType);
    }
    public function suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("7now-suggest", $params, $responseType);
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

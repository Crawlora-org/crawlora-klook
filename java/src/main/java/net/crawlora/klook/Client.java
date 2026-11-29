package net.crawlora.klook;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Klook endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 19;
    public static final List<String> OPERATION_IDS = List.of(
            "klook-activity",
            "klook-attractions-categories",
            "klook-attractions-destinations",
            "klook-attractions-highlights",
            "klook-attractions-search",
            "klook-attractions-suggest",
            "klook-categories",
            "klook-cities",
            "klook-destinations",
            "klook-hot",
            "klook-interests",
            "klook-recommendations",
            "klook-reviews",
            "klook-search",
            "klook-search-filters",
            "klook-search-hot-keywords",
            "klook-search-unified",
            "klook-suggest",
            "klook-verticals"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("klook-activity", new Operation("klook-activity", "GET", "/klook/activities/{activity_id}", Map.ofEntries(Map.entry("activity_id", new Param("activity_id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("klook-attractions-categories", new Operation("klook-attractions-categories", "GET", "/klook/attractions/categories", Map.of(), List.of("application/json")));
        operations.put("klook-attractions-destinations", new Operation("klook-attractions-destinations", "GET", "/klook/attractions/destinations", Map.ofEntries(Map.entry("city_id", new Param("city_id", "query", false, "integer", List.of(), "csv")), Map.entry("country_id", new Param("country_id", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("klook-attractions-highlights", new Operation("klook-attractions-highlights", "GET", "/klook/attractions/highlights", Map.ofEntries(Map.entry("city_id", new Param("city_id", "query", false, "integer", List.of(), "csv")), Map.entry("country_id", new Param("country_id", "query", false, "integer", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("city", "country"), "csv"))), List.of("application/json")));
        operations.put("klook-attractions-search", new Operation("klook-attractions-search", "GET", "/klook/attractions/search", Map.ofEntries(Map.entry("city_id", new Param("city_id", "query", false, "integer", List.of(), "csv")), Map.entry("category_id", new Param("category_id", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("recommended", "bestselling", "top_rated", "price_low_to_high", "newest"), "csv")), Map.entry("price_min", new Param("price_min", "query", false, "integer", List.of(), "csv")), Map.entry("price_max", new Param("price_max", "query", false, "integer", List.of(), "csv")), Map.entry("service_lang_tag", new Param("service_lang_tag", "query", false, "integer", List.of(), "csv")), Map.entry("duration_tag", new Param("duration_tag", "query", false, "integer", List.of(), "csv")), Map.entry("other_filters_tag", new Param("other_filters_tag", "query", false, "integer", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("klook-attractions-suggest", new Operation("klook-attractions-suggest", "GET", "/klook/attractions/suggest", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("klook-categories", new Operation("klook-categories", "GET", "/klook/categories", Map.of(), List.of("application/json")));
        operations.put("klook-cities", new Operation("klook-cities", "GET", "/klook/cities", Map.ofEntries(Map.entry("scope", new Param("scope", "query", false, "string", List.of("city", "country"), "csv")), Map.entry("query", new Param("query", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("klook-destinations", new Operation("klook-destinations", "GET", "/klook/destinations", Map.of(), List.of("application/json")));
        operations.put("klook-hot", new Operation("klook-hot", "GET", "/klook/hot", Map.of(), List.of("application/json")));
        operations.put("klook-interests", new Operation("klook-interests", "GET", "/klook/interests", Map.of(), List.of("application/json")));
        operations.put("klook-recommendations", new Operation("klook-recommendations", "GET", "/klook/recommendations", Map.ofEntries(Map.entry("city_id", new Param("city_id", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("klook-reviews", new Operation("klook-reviews", "GET", "/klook/reviews", Map.ofEntries(Map.entry("city_id", new Param("city_id", "query", true, "integer", List.of(), "csv")), Map.entry("vertical", new Param("vertical", "query", false, "string", List.of("experiences", "attractions"), "csv"))), List.of("application/json")));
        operations.put("klook-search", new Operation("klook-search", "GET", "/klook/search", Map.ofEntries(Map.entry("query", new Param("query", "query", false, "string", List.of(), "csv")), Map.entry("city_id", new Param("city_id", "query", false, "integer", List.of(), "csv")), Map.entry("category_id", new Param("category_id", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("recommended", "bestselling", "top_rated", "price_low_to_high", "newest"), "csv")), Map.entry("price_min", new Param("price_min", "query", false, "integer", List.of(), "csv")), Map.entry("price_max", new Param("price_max", "query", false, "integer", List.of(), "csv")), Map.entry("interest_tag", new Param("interest_tag", "query", false, "integer", List.of(), "csv")), Map.entry("service_lang_tag", new Param("service_lang_tag", "query", false, "integer", List.of(), "csv")), Map.entry("duration_tag", new Param("duration_tag", "query", false, "integer", List.of(), "csv")), Map.entry("other_filters_tag", new Param("other_filters_tag", "query", false, "integer", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("klook-search-filters", new Operation("klook-search-filters", "GET", "/klook/search/filters", Map.ofEntries(Map.entry("vertical", new Param("vertical", "query", false, "string", List.of("experiences", "attractions"), "csv")), Map.entry("city_id", new Param("city_id", "query", false, "integer", List.of(), "csv")), Map.entry("category_id", new Param("category_id", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("klook-search-hot-keywords", new Operation("klook-search-hot-keywords", "GET", "/klook/search/hot-keywords", Map.ofEntries(Map.entry("city_id", new Param("city_id", "query", false, "integer", List.of(), "csv")), Map.entry("country_id", new Param("country_id", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("klook-search-unified", new Operation("klook-search-unified", "GET", "/klook/search/unified", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("klook-suggest", new Operation("klook-suggest", "GET", "/klook/suggest", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("klook-verticals", new Operation("klook-verticals", "GET", "/klook/verticals", Map.of(), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Klook operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object activity(Map<String, ?> params) { return request("klook-activity", params); }
    public Object attractionsCategories(Map<String, ?> params) { return request("klook-attractions-categories", params); }
    public Object attractionsDestinations(Map<String, ?> params) { return request("klook-attractions-destinations", params); }
    public Object attractionsHighlights(Map<String, ?> params) { return request("klook-attractions-highlights", params); }
    public Object attractionsSearch(Map<String, ?> params) { return request("klook-attractions-search", params); }
    public Object attractionsSuggest(Map<String, ?> params) { return request("klook-attractions-suggest", params); }
    public Object categories(Map<String, ?> params) { return request("klook-categories", params); }
    public Object cities(Map<String, ?> params) { return request("klook-cities", params); }
    public Object destinations(Map<String, ?> params) { return request("klook-destinations", params); }
    public Object hot(Map<String, ?> params) { return request("klook-hot", params); }
    public Object interests(Map<String, ?> params) { return request("klook-interests", params); }
    public Object recommendations(Map<String, ?> params) { return request("klook-recommendations", params); }
    public Object reviews(Map<String, ?> params) { return request("klook-reviews", params); }
    public Object search(Map<String, ?> params) { return request("klook-search", params); }
    public Object searchFilters(Map<String, ?> params) { return request("klook-search-filters", params); }
    public Object searchHotKeywords(Map<String, ?> params) { return request("klook-search-hot-keywords", params); }
    public Object searchUnified(Map<String, ?> params) { return request("klook-search-unified", params); }
    public Object suggest(Map<String, ?> params) { return request("klook-suggest", params); }
    public Object verticals(Map<String, ?> params) { return request("klook-verticals", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}

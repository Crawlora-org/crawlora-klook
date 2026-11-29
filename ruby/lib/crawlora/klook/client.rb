require "json"
require "net/http"
require "uri"

module Crawlora
  module Klook
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"klook-activity": {"bodyParam": null, "bodyRequired": false, "id": "klook-activity", "method": "GET", "params": [{"description": "Klook activity id from /klook/search", "in": "path", "name": "activity_id", "required": true, "type": "integer", "x-example": 4099}], "path": "/klook/activities/{activity_id}", "pathParams": ["activity_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "klook-attractions-categories": {"bodyParam": null, "bodyRequired": false, "id": "klook-attractions-categories", "method": "GET", "params": [], "path": "/klook/attractions/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "klook-attractions-destinations": {"bodyParam": null, "bodyRequired": false, "id": "klook-attractions-destinations", "method": "GET", "params": [{"description": "Klook city id; adds nearby cities and scopes the hot-city list", "in": "query", "name": "city_id", "type": "integer", "x-example": 28}, {"description": "Klook destination-country id from /klook/destinations; adds the hot-city list", "in": "query", "name": "country_id", "type": "integer", "x-example": 12}], "path": "/klook/attractions/destinations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "type": "integer"}, {"in": "query", "name": "country_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-attractions-highlights": {"bodyParam": null, "bodyRequired": false, "id": "klook-attractions-highlights", "method": "GET", "params": [{"description": "Klook city id; required when type is city", "in": "query", "name": "city_id", "type": "integer", "x-example": 28}, {"description": "Klook country id; required when type is country", "in": "query", "name": "country_id", "type": "integer", "x-example": 12}, {"default": "city", "description": "Highlight scope", "enum": ["city", "country"], "in": "query", "name": "type", "type": "string"}], "path": "/klook/attractions/highlights", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "type": "integer"}, {"in": "query", "name": "country_id", "type": "integer"}, {"enum": ["city", "country"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "klook-attractions-search": {"bodyParam": null, "bodyRequired": false, "id": "klook-attractions-search", "method": "GET", "params": [{"description": "Klook city id from /klook/destinations; omit to browse globally", "in": "query", "name": "city_id", "type": "integer", "x-example": 28}, {"description": "Klook attraction category id from /klook/attractions/categories", "in": "query", "name": "category_id", "type": "integer", "x-example": 3}, {"default": "recommended", "description": "Result ordering", "enum": ["recommended", "bestselling", "top_rated", "price_low_to_high", "newest"], "in": "query", "name": "sort", "type": "string"}, {"description": "Minimum price in the response currency; requires price_max", "in": "query", "name": "price_min", "type": "integer", "x-example": 0}, {"description": "Maximum price in the response currency; requires price_min", "in": "query", "name": "price_max", "type": "integer", "x-example": 300}, {"description": "Guided-language tag id, e.g. 3029 (English guided)", "in": "query", "name": "service_lang_tag", "type": "integer", "x-example": 3029}, {"description": "Duration tag id, e.g. 7959 (0-3 hours)", "in": "query", "name": "duration_tag", "type": "integer", "x-example": 7959}, {"description": "Other-filter tag id, e.g. 3013 (Free cancellation)", "in": "query", "name": "other_filters_tag", "type": "integer", "x-example": 3013}, {"default": 1, "description": "1-based result page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"default": 20, "description": "Results per page, 1-50", "in": "query", "name": "per_page", "type": "integer", "x-example": 20}], "path": "/klook/attractions/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "type": "integer"}, {"in": "query", "name": "category_id", "type": "integer"}, {"enum": ["recommended", "bestselling", "top_rated", "price_low_to_high", "newest"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "price_min", "type": "integer"}, {"in": "query", "name": "price_max", "type": "integer"}, {"in": "query", "name": "service_lang_tag", "type": "integer"}, {"in": "query", "name": "duration_tag", "type": "integer"}, {"in": "query", "name": "other_filters_tag", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-attractions-suggest": {"bodyParam": null, "bodyRequired": false, "id": "klook-attractions-suggest", "method": "GET", "params": [{"description": "Text to complete, 2-80 characters", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "hong"}, {"default": 10, "description": "Maximum activities to return, 1-20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/klook/attractions/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-categories": {"bodyParam": null, "bodyRequired": false, "id": "klook-categories", "method": "GET", "params": [], "path": "/klook/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "klook-cities": {"bodyParam": null, "bodyRequired": false, "id": "klook-cities", "method": "GET", "params": [{"default": "city", "description": "Inventory to list", "enum": ["city", "country"], "in": "query", "name": "scope", "type": "string"}, {"description": "Case-insensitive slug substring or exact id; at most 80 characters", "in": "query", "name": "query", "type": "string", "x-example": "tokyo"}, {"default": 1, "description": "1-based page of the filtered inventory", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"default": 100, "description": "Entries per page, 1-500", "in": "query", "name": "per_page", "type": "integer", "x-example": 100}], "path": "/klook/cities", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["city", "country"], "in": "query", "name": "scope", "type": "string"}, {"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-destinations": {"bodyParam": null, "bodyRequired": false, "id": "klook-destinations", "method": "GET", "params": [], "path": "/klook/destinations", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "klook-hot": {"bodyParam": null, "bodyRequired": false, "id": "klook-hot", "method": "GET", "params": [], "path": "/klook/hot", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "klook-interests": {"bodyParam": null, "bodyRequired": false, "id": "klook-interests", "method": "GET", "params": [], "path": "/klook/interests", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "klook-recommendations": {"bodyParam": null, "bodyRequired": false, "id": "klook-recommendations", "method": "GET", "params": [{"description": "Klook city id to scope the curated sections to", "in": "query", "name": "city_id", "type": "integer", "x-example": 28}], "path": "/klook/recommendations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-reviews": {"bodyParam": null, "bodyRequired": false, "id": "klook-reviews", "method": "GET", "params": [{"description": "Klook city id from /klook/destinations", "in": "query", "name": "city_id", "required": true, "type": "integer", "x-example": 28}, {"default": "experiences", "description": "Review feed to read", "enum": ["experiences", "attractions"], "in": "query", "name": "vertical", "type": "string"}], "path": "/klook/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "required": true, "type": "integer"}, {"enum": ["experiences", "attractions"], "in": "query", "name": "vertical", "type": "string"}], "security": ["ApiKeyAuth"]}, "klook-search": {"bodyParam": null, "bodyRequired": false, "id": "klook-search", "method": "GET", "params": [{"description": "Free-text activity search. At least one of query, city_id or category_id is required.", "in": "query", "name": "query", "type": "string", "x-example": "universal studios"}, {"description": "Klook city id from /klook/destinations or /klook/suggest", "in": "query", "name": "city_id", "type": "integer", "x-example": 28}, {"description": "Klook category id from /klook/categories", "in": "query", "name": "category_id", "type": "integer", "x-example": 9}, {"default": "recommended", "description": "Result ordering", "enum": ["recommended", "bestselling", "top_rated", "price_low_to_high", "newest"], "in": "query", "name": "sort", "type": "string"}, {"description": "Minimum price in the response currency; requires price_max", "in": "query", "name": "price_min", "type": "integer", "x-example": 0}, {"description": "Maximum price in the response currency; requires price_min", "in": "query", "name": "price_max", "type": "integer", "x-example": 500}, {"description": "Interest/topic id from /klook/search/filters; browse only, not with query", "in": "query", "name": "interest_tag", "type": "integer", "x-example": 49423}, {"description": "Guided-language id from /klook/search/filters", "in": "query", "name": "service_lang_tag", "type": "integer", "x-example": 3029}, {"description": "Duration-bucket id from /klook/search/filters", "in": "query", "name": "duration_tag", "type": "integer", "x-example": 7959}, {"description": "Service/feature id from /klook/search/filters", "in": "query", "name": "other_filters_tag", "type": "integer", "x-example": 3013}, {"default": 1, "description": "1-based result page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"default": 20, "description": "Results per page, 1-50", "in": "query", "name": "per_page", "type": "integer", "x-example": 20}], "path": "/klook/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "city_id", "type": "integer"}, {"in": "query", "name": "category_id", "type": "integer"}, {"enum": ["recommended", "bestselling", "top_rated", "price_low_to_high", "newest"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "price_min", "type": "integer"}, {"in": "query", "name": "price_max", "type": "integer"}, {"in": "query", "name": "interest_tag", "type": "integer"}, {"in": "query", "name": "service_lang_tag", "type": "integer"}, {"in": "query", "name": "duration_tag", "type": "integer"}, {"in": "query", "name": "other_filters_tag", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-search-filters": {"bodyParam": null, "bodyRequired": false, "id": "klook-search-filters", "method": "GET", "params": [{"default": "experiences", "description": "Product vertical whose filters to return", "enum": ["experiences", "attractions"], "in": "query", "name": "vertical", "type": "string"}, {"description": "Klook city id from /klook/destinations to scope the metadata", "in": "query", "name": "city_id", "type": "integer", "x-example": 28}, {"description": "Category id from /klook/categories (experiences) or /klook/attractions/categories (attractions) to scope the metadata", "in": "query", "name": "category_id", "type": "integer", "x-example": 3}], "path": "/klook/search/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["experiences", "attractions"], "in": "query", "name": "vertical", "type": "string"}, {"in": "query", "name": "city_id", "type": "integer"}, {"in": "query", "name": "category_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-search-hot-keywords": {"bodyParam": null, "bodyRequired": false, "id": "klook-search-hot-keywords", "method": "GET", "params": [{"description": "Klook city id from /klook/destinations or /klook/suggest to scope the start-page hot words; ignored when country_id is set", "in": "query", "name": "city_id", "type": "integer", "x-example": 28}, {"description": "Klook country id from /klook/destinations to read the destination-page hot words instead of the start-page set", "in": "query", "name": "country_id", "type": "integer", "x-example": 12}], "path": "/klook/search/hot-keywords", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "type": "integer"}, {"in": "query", "name": "country_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-search-unified": {"bodyParam": null, "bodyRequired": false, "id": "klook-search-unified", "method": "GET", "params": [{"description": "Partial text to suggest for, 1-80 characters", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "tokyo"}], "path": "/klook/search/unified", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "klook-suggest": {"bodyParam": null, "bodyRequired": false, "id": "klook-suggest", "method": "GET", "params": [{"description": "Text to complete, 2-80 characters", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "tokyo"}, {"default": 10, "description": "Maximum activities to return, 1-20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/klook/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "klook-verticals": {"bodyParam": null, "bodyRequired": false, "id": "klook-verticals", "method": "GET", "params": [], "path": "/klook/verticals", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["klook-activity", "klook-attractions-categories", "klook-attractions-destinations", "klook-attractions-highlights", "klook-attractions-search", "klook-attractions-suggest", "klook-categories", "klook-cities", "klook-destinations", "klook-hot", "klook-interests", "klook-recommendations", "klook-reviews", "klook-search", "klook-search-filters", "klook-search-hot-keywords", "klook-search-unified", "klook-suggest", "klook-verticals"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-klook-ruby/0.2.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('activity') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-activity', params, response_type: response_type)
      end
      define_method('attractions_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-attractions-categories', params, response_type: response_type)
      end
      define_method('attractions_destinations') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-attractions-destinations', params, response_type: response_type)
      end
      define_method('attractions_highlights') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-attractions-highlights', params, response_type: response_type)
      end
      define_method('attractions_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-attractions-search', params, response_type: response_type)
      end
      define_method('attractions_suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-attractions-suggest', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-categories', params, response_type: response_type)
      end
      define_method('cities') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-cities', params, response_type: response_type)
      end
      define_method('destinations') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-destinations', params, response_type: response_type)
      end
      define_method('hot') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-hot', params, response_type: response_type)
      end
      define_method('interests') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-interests', params, response_type: response_type)
      end
      define_method('recommendations') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-recommendations', params, response_type: response_type)
      end
      define_method('reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-reviews', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-search', params, response_type: response_type)
      end
      define_method('search_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-search-filters', params, response_type: response_type)
      end
      define_method('search_hot_keywords') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-search-hot-keywords', params, response_type: response_type)
      end
      define_method('search_unified') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-search-unified', params, response_type: response_type)
      end
      define_method('suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-suggest', params, response_type: response_type)
      end
      define_method('verticals') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('klook-verticals', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end

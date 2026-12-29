require "json"
require "net/http"
require "uri"

module Crawlora
  module SevenNow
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
      {"7now-catalog": {"bodyParam": null, "bodyRequired": false, "id": "7now-catalog", "method": "GET", "params": [{"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39226"}, {"description": "Accepted but inert -- store_id alone selects the store; responses are byte-identical with any value or none. Forwarded upstream for fidelity with 7now.com's own client.", "in": "query", "name": "lat", "type": "number", "x-example": 40.747508}, {"description": "Accepted but inert -- see lat.", "in": "query", "name": "lon", "type": "number", "x-example": -73.989099}, {"description": "Pagination offset, applied uniformly to every catalog section. Defaults to 0.", "in": "query", "name": "skip", "type": "integer", "x-example": 0}, {"description": "Max items returned per catalog section, 1-50. Defaults to 20.", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/7now/catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_id", "required": true, "type": "string"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}, {"in": "query", "name": "skip", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "7now-categories": {"bodyParam": null, "bodyRequired": false, "id": "7now-categories", "method": "GET", "params": [{"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39640"}, {"description": "Accepted but inert -- store_id alone selects the store; responses are byte-identical with any value or none. Forwarded upstream for fidelity with 7now.com's own client.", "in": "query", "name": "lat", "type": "number", "x-example": 40.712775}, {"description": "Accepted but inert -- see lat.", "in": "query", "name": "lon", "type": "number", "x-example": -74.005973}], "path": "/7now/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_id", "required": true, "type": "string"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}], "security": ["ApiKeyAuth"]}, "7now-category": {"bodyParam": null, "bodyRequired": false, "id": "7now-category", "method": "GET", "params": [{"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39226"}, {"description": "Category id, from GET /7now/categories -- either a department or a merchandising shelf.", "in": "query", "name": "category_id", "required": true, "type": "string", "x-example": "48423"}, {"description": "Restrict to one subcategory group by exact name (from a prior call's subcategories[].name).", "in": "query", "name": "subcategory", "type": "string", "x-example": "Pizza"}, {"description": "Pagination offset, applied uniformly to every subcategory group. Defaults to 0.", "in": "query", "name": "skip", "type": "integer", "x-example": 0}, {"description": "Max items returned per subcategory group, 1-50. Defaults to 20.", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/7now/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_id", "required": true, "type": "string"}, {"in": "query", "name": "category_id", "required": true, "type": "string"}, {"in": "query", "name": "subcategory", "type": "string"}, {"in": "query", "name": "skip", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "7now-combo": {"bodyParam": null, "bodyRequired": false, "id": "7now-combo", "method": "GET", "params": [{"description": "Promotion id, from GET /7now/combos' combos[].promo_id.", "in": "query", "name": "promo_id", "required": true, "type": "string", "x-example": "6a849a8fa1df2409010c719f"}, {"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39640"}], "path": "/7now/combo", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "promo_id", "required": true, "type": "string"}, {"in": "query", "name": "store_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "7now-combos": {"bodyParam": null, "bodyRequired": false, "id": "7now-combos", "method": "GET", "params": [{"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39640"}, {"description": "Accepted but inert -- store_id alone selects the store; responses are byte-identical with any value or none. Forwarded upstream for fidelity with 7now.com's own client.", "in": "query", "name": "lat", "type": "number", "x-example": 40.712775}, {"description": "Accepted but inert -- see lat.", "in": "query", "name": "lon", "type": "number", "x-example": -74.005973}], "path": "/7now/combos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_id", "required": true, "type": "string"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}], "security": ["ApiKeyAuth"]}, "7now-deals": {"bodyParam": null, "bodyRequired": false, "id": "7now-deals", "method": "GET", "params": [{"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39640"}, {"description": "Accepted but inert -- store_id alone selects the store; responses are byte-identical with any value or none. Forwarded upstream for fidelity with 7now.com's own client.", "in": "query", "name": "lat", "type": "number", "x-example": 40.712775}, {"description": "Accepted but inert -- see lat.", "in": "query", "name": "lon", "type": "number", "x-example": -74.005973}, {"description": "Pagination offset. Defaults to 0.", "in": "query", "name": "skip", "type": "integer", "x-example": 0}, {"description": "Max items returned, 1-100. Defaults to 20.", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/7now/deals", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_id", "required": true, "type": "string"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}, {"in": "query", "name": "skip", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "7now-offers": {"bodyParam": null, "bodyRequired": false, "id": "7now-offers", "method": "GET", "params": [{"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39640"}, {"description": "Accepted but inert -- store_id alone selects the store; responses are byte-identical with any value or none. Forwarded upstream for fidelity with 7now.com's own client.", "in": "query", "name": "lat", "type": "number", "x-example": 40.712775}, {"description": "Accepted but inert -- see lat.", "in": "query", "name": "lon", "type": "number", "x-example": -74.005973}], "path": "/7now/offers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_id", "required": true, "type": "string"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}], "security": ["ApiKeyAuth"]}, "7now-popular": {"bodyParam": null, "bodyRequired": false, "id": "7now-popular", "method": "GET", "params": [{"description": "7NOW store id, from GET /7now/stores. Selects that store's regional index within the chosen vertical; omit for the vertical-wide list. Ignored by the restaurant vertical.", "in": "query", "name": "store_id", "type": "string", "x-example": "39226"}, {"description": "Which trending index to read. One of: convenience, restaurant, global. Defaults to convenience.", "enum": ["convenience", "restaurant", "global"], "in": "query", "name": "vertical", "type": "string", "x-example": "convenience"}], "path": "/7now/popular", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_id", "type": "string"}, {"enum": ["convenience", "restaurant", "global"], "in": "query", "name": "vertical", "type": "string"}], "security": ["ApiKeyAuth"]}, "7now-product": {"bodyParam": null, "bodyRequired": false, "id": "7now-product", "method": "GET", "params": [{"description": "7NOW product id, from GET /7now/search, /7now/catalog or /7now/category.", "in": "query", "name": "product_id", "required": true, "type": "string", "x-example": "178322-2-6-2"}, {"description": "7NOW store id, from GET /7now/stores. Selects the store whose price, availability and promotions the record carries. Defaults to 39226.", "in": "query", "name": "store_id", "type": "string", "x-example": "39226"}], "path": "/7now/product", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_id", "required": true, "type": "string"}, {"in": "query", "name": "store_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "7now-promotion": {"bodyParam": null, "bodyRequired": false, "id": "7now-promotion", "method": "GET", "params": [{"description": "Promotion id, from GET /7now/deals' items[].promos[].id.", "in": "query", "name": "promo_id", "required": true, "type": "string", "x-example": "6a9746d488cc35e1bbff1584"}, {"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39640"}, {"description": "Pagination offset. Defaults to 0.", "in": "query", "name": "skip", "type": "integer", "x-example": 0}, {"description": "Max items returned, 1-100. Defaults to 20.", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/7now/promotion", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "promo_id", "required": true, "type": "string"}, {"in": "query", "name": "store_id", "required": true, "type": "string"}, {"in": "query", "name": "skip", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "7now-search": {"bodyParam": null, "bodyRequired": false, "id": "7now-search", "method": "GET", "params": [{"description": "7NOW store id, from GET /7now/stores.", "in": "query", "name": "store_id", "required": true, "type": "string", "x-example": "39226"}, {"description": "Keyword search term.", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "pizza"}, {"description": "Pagination offset. Defaults to 0.", "in": "query", "name": "skip", "type": "integer", "x-example": 0}, {"description": "Max results returned, 1-50. Defaults to 20.", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/7now/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_id", "required": true, "type": "string"}, {"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "skip", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "7now-stores": {"bodyParam": null, "bodyRequired": false, "id": "7now-stores", "method": "GET", "params": [{"description": "Free-text delivery address, street, city and state, or postal code.", "in": "query", "name": "address", "required": true, "type": "string", "x-example": "350 5th Ave, New York, NY"}], "path": "/7now/stores", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "address", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "7now-suggest": {"bodyParam": null, "bodyRequired": false, "id": "7now-suggest", "method": "GET", "params": [{"description": "Partial search term, at least 3 characters.", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "chi"}, {"description": "Which search index to complete against. One of: convenience, restaurant, global. Defaults to convenience.", "enum": ["convenience", "restaurant", "global"], "in": "query", "name": "vertical", "type": "string", "x-example": "convenience"}], "path": "/7now/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["convenience", "restaurant", "global"], "in": "query", "name": "vertical", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["7now-catalog", "7now-categories", "7now-category", "7now-combo", "7now-combos", "7now-deals", "7now-offers", "7now-popular", "7now-product", "7now-promotion", "7now-search", "7now-stores", "7now-suggest"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-7now-ruby/0.1.0", transport: nil)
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

            define_method('catalog') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('7now-catalog', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('7now-categories', params, response_type: response_type)
      end
      define_method('category') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('7now-category', params, response_type: response_type)
      end
      define_method('combo') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('7now-combo', params, response_type: response_type)
      end
      define_method('combos') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('7now-combos', params, response_type: response_type)
      end
      define_method('deals') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('7now-deals', params, response_type: response_type)
      end
      define_method('offers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('7now-offers', params, response_type: response_type)
      end
      define_method('popular') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('7now-popular', params, response_type: response_type)
      end
      define_method('product') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('7now-product', params, response_type: response_type)
      end
      define_method('promotion') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('7now-promotion', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('7now-search', params, response_type: response_type)
      end
      define_method('stores') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('7now-stores', params, response_type: response_type)
      end
      define_method('suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('7now-suggest', params, response_type: response_type)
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

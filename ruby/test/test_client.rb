require "json"
require "minitest/autorun"
require "crawlora/7now"

class PlatformClientTest < Minitest::Test
  def test_operation_allowlist_and_mocked_request
    calls = []
    transport = lambda do |url, headers, timeout|
      calls << [url, headers, timeout]
      { status: 200, headers: { "content-type" => "application/json" }, body: '{"ok":true}' }
    end
    client = Crawlora::SevenNow::Client.new(
      api_key: "test-key",
      base_url: "https://api.example.test/api/v1",
      transport: transport
    )

    result = client.request("7now-stores", JSON.parse("{\"address\": \"350 5th Ave, New York, NY\"}"))
    assert_equal({ "ok" => true }, result)
    assert_equal 1, calls.length
    assert calls.first[0].start_with?("https://api.example.test/api/v1/7now/stores"), calls.first[0]
    assert_equal ["test-key"], calls.first[1]["x-api-key"]
    assert_equal 13, Crawlora::SevenNow::Client.operation_count
    default_client = Crawlora::SevenNow::Client.new(api_key: "test-key", transport: transport)
    assert_equal "https://api.crawlora.net/api/v1", default_client.base_url
    assert_raises(Crawlora::SevenNow::Errors::ClientError) do
      client.request("unlisted-operation")
    end
  ensure
    client&.close
    default_client&.close
  end
end

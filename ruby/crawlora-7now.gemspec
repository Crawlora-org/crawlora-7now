require_relative "lib/crawlora/7now/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-7now"
  spec.version = Crawlora::SevenNow::VERSION
  spec.summary = "7NOW API client for Crawlora (13 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted 7NOW API. Access store discovery, product catalogs, category and keyword search, deals, and availability. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=7now-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-7now", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-7now/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end

require_relative "lib/crawlora/klook/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-klook"
  spec.version = Crawlora::Klook::VERSION
  spec.summary = "Klook API client for Crawlora (19 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Klook API. Access public activity and attraction discovery, destinations, and reviews. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=klook-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-klook", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-klook/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end

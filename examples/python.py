import os

from crawlora_klook import KlookClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with KlookClient(api_key=api_key) as client:
    categories = client.categories()
    print('categories', categories)
    search = client.search(query='museum', city_id=28)
    print('search', search)

import os

from crawlora_7now import SevenNowClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SevenNowClient(api_key=api_key) as client:
    stores = client.stores(address='350 5th Ave, New York, NY')
    print('stores', stores)
    search = client.search(store_id='39226', q='pizza')
    print('search', search)

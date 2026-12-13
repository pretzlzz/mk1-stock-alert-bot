import os
import json
import urllib.request

webhook = os.getenv("MK1_STOCK_WEBHOOK")

if not webhook:
    raise RuntimeError("Missing MK1_STOCK_WEBHOOK environment variable")

message = {
    "content": "🟢 MK1 Stock Alert Bot is connected! "
               "Stock monitoring will be added once an inventory source is available."
}

request = urllib.request.Request(
    webhook,
    data=json.dumps(message).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST"
)

with urllib.request.urlopen(request) as response:
    print("Discord connection test:", response.status)

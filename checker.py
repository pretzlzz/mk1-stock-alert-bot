
import json

with open("stock.json", "r") as file:
    data = json.load(file)

watchlist = data["watchlist"]
stock = data["current_stock"]

matches = [
    item for item in stock
    if item.lower() in [wanted.lower() for wanted in watchlist]
]

if matches:
    print("MATCHES FOUND!")
    for item in matches:
        print("⭐", item)
else:
    print("No wanted components found.")

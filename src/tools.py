import json
from datetime import datetime, timedelta, timezone

with open("data/products.json") as f:
    PRODUCTS = json.load(f)


with open("data/orders.json") as f:
    ORDERS = json.load(f)

# Product assist tools

def product_search(query, price_max=None, tags=None):
    results = []
    for p in PRODUCTS:
        if tags and not any(tag in p["tags"] for tag in tags):
            continue
        if price_max is not None and p["price"] > price_max:
            continue
        results.append(p)
    return sorted(results, key=lambda x: x["price"])[:2]


def size_recommender(user_input, products):
    rec = {}
    for p in products:
        sizes = p["sizes"]
        if "M" in sizes:
            rec[p["id"]] = "M"
        else:
            rec[p["id"]] = sizes[0]
    return rec


def eta_by_zip(zip_code):
    return "2-5 business days via standard ground"


# Order help tools

def order_lookup(order_id, email):
    for o in ORDERS:
        if o["order_id"] == order_id and o["email"] == email:
            return o
    return None


def order_cancel(order_id, now):
    order = next((o for o in ORDERS if o["order_id"] == order_id), None)
    if not order:
        return False, "order not found"
    created = datetime.fromisoformat(order["created_at"].replace("Z", "+00:00"))
    diff = now - created
    if diff <= timedelta(minutes=60):
        return True, "eligible"
    else:
        return False, "order already shipped, not eligible for cancel"

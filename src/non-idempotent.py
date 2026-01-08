transformed = []

def transform_orders(raw_orders):

    for order in raw_orders:
        transformed.append({
            "order_id": order["order_id"],
            "amount": float(order["amount"]),
            "country": order["country"].upper()
        })
    return transformed

sample_orders = [
    {"order_id": 1, "amount": "100", "country": "us"},
    {"order_id": 2, "amount": "200", "country": "in"}
]

print(transform_orders(sample_orders))

print(transform_orders(sample_orders))

print(transform_orders(sample_orders))
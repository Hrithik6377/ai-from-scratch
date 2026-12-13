sample_orders = [
    {"timestamp": "2026-12-12 09:09:28", "items": {"cola": 5}, "total": 212.4},
    {"timestamp": "2026-12-12 11:30:00", "items": {"sprite": 2, "water": 3}, "total": 153.4},
    {"timestamp": "2026-12-12 14:15:10", "items": {"cola": 3, "maaza": 4}, "total": 318.6},
    {"timestamp": "2026-12-12 18:45:00", "items": {"sprite": 4, "cola": 2}, "total": 233.64},
]

big_orders = []
for order in sample_orders:
    if order["total"]>=200:
        big_orders.append(order)

print("1. Big Orders (Rs. 200+):", len(big_orders))

biggest_order = sample_orders[0]
for order in sample_orders:
    if order["total"]> biggest_order["total"]:
        biggest_order = order

print("2. highest bill : Rs. ", biggest_order["total"], "at", biggest_order["timestamp"])

drink_totals ={}
for order in sample_orders:
    for drink, qty in order["items"].items():
        drink_totals[drink] = drink_totals.get(drink, 0) + qty

print("3. total bottles sold per drink", drink_totals)
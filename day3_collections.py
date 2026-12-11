inventory = {"cola" : 40, "sprite" : 38, "water" : 20, "maaza" : 35}
print(inventory.get("pepsi",0))
inventory.update({"cola" : 45, "soda" : 25})
removed = inventory.pop("water")
print(removed)
for item, price in inventory.items():
    print(item, price)


order_ids = [101, 102, 101, 104, 102, 105]
unique_ids = set(order_ids)
print(unique_ids)
unique_ids.add(106)
unique_ids.discard(999)
print(unique_ids)
today = {"panjim", "mapusa", "old goa"}
yesterday = {"old goa", "ponda", "marhao"}
print(today & yesterday)
print(today | yesterday)
print(today - yesterday)


premium_items = [item for item,price in inventory.items() if price > 30]
print(premium_items)

discounted = { item : round(price * 0.9, 2) for item, price in inventory.items()}
print(discounted)
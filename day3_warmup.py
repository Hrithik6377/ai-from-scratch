while True:
    price = float(input("enter price: "))
    if price<=0:
        print(" invalid price")
    else:
        print("valid price")
        break
    
items = ["cola", "sprite", "fanta", "pepsi"]
for i, item in enumerate(items, start=1):
    print(f"{i}. {item}")

order = ("crate", 240, 3)
item, price, qty = order
total = price * qty
print(f"{qty} * {item} = {total}")

cart = ["water", "soda"]
result = cart.append("juice")
print(result)
print(cart)


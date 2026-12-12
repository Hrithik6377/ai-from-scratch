import json
from datetime import datetime
from pathlib import Path

CATALOG_FILE= Path("catalog.json")
ORDERS_FILE= Path("orders.json")

def load_json_safe(path, default):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default
    except json.JSONDecodeError:
        return default

def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def show_catalog(catalog):
    print("\n ----- catalog -------")
    for item, price in catalog.items():
        print(item, "-Rs.", price)

def add_item(catalog, cart):
    item= input("enter the item name: ").strip().lower()
    if item not in catalog:
        print("item not found")
        return
    try:
        qty=int(input("enter quantity: ").strip())
    except ValueError:
        print("please enter a valid number")
        return

    if qty<=0:
        print("quantity must be greater than 0")
        return

    cart[item]= cart.get(item, 0) + qty
    print("added", qty, item,"to cart")

def checkout(catalog, cart):
    if not cart:
        print("empty cart")
        return

    subtotal=0
    for item, qty in cart.items():
        subtotal += catalog[item] * qty

    if subtotal>=200:
        discount = round(subtotal * 0.10,2)
    else:
        discount=0

    after_discount= subtotal - discount
    gst = round(after_discount * 0.18,2)
    total=round(after_discount + gst,2)

    print("\n ----- reciept ---------")
    for item, qty in cart.items():
        print(item,"x", qty, "=", catalog[item] *qty)
    print("subtotal: ", subtotal)
    print("discount: ", discount)
    print("gst: ", gst)
    print("total: ", total)

    order ={
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "items": cart,
        "subtotal": subtotal,
        "discount": discount,
        "gst": gst,
        "total": total,
        }
    orders = load_json_safe(ORDERS_FILE, [])
    orders.append(order)
    save_json(ORDERS_FILE, orders)
    print("order saved to orders.json!")

    cart.clear()

def view_history():
    orders = load_json_safe(ORDERS_FILE, [])
    if not orders:
        print("\n no past orders found.")
        return

    print("\n ---- order history ----")
    count =1
    grand_total=0

    for order in orders:
        print(count, "|", order["timestamp"], "| items:", order["items"], "| total:Rs.", order["total"])
        grand_total += order["total"]
        count +=1

    print("total orders: ",len(order), "| cumulative sales: Rs.", round(grand_total, 2))

def main():

    catalog = load_json_safe(CATALOG_FILE, {})
    if not catalog:
        print("Error: catalog.json is missing or empty.")
        return
    cart = {}

    while True:
        print("\n order engine v2")
        print("1. show catalog")
        print("2. Add item")
        print("3. checkout")
        print("4. view order history")
        print("5. exit")

        choice = input("enter your choice (1-5):").strip()

        if choice == "1":
            show_catalog(catalog)
        elif choice =="2":
            add_item(catalog, cart)
        elif choice =="3":
            checkout(catalog, cart)
        elif choice =="4":
            view_history()
        elif choice =="5":
            print("goodbye!")
            break
        else:
            print("invalid choice. please enter (1-5)")

if __name__ == "__main__":
    main()          

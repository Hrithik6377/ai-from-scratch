from datetime import datetime
from pathlib import Path
from storage import load_json_safe, save_json
from reports import view_history, sales_report

CATALOG_FILE = Path("catalog.json")
ORDERS_FILE =Path("orders.json")

def show_catalog(catalog):
    print("\n catalog")
    for item,price in catalog.items():
        print(item,"-Rs. ", price)

def add_item(catalog,cart):
    item=input("enter the name: ").strip().lower()
    if item not in catalog:
        print(" item not found.")
        return

    try:
        qty = int(input("enter quantity:").strip())
    except ValueError:
        print("please enter a valid whole number.")
        return

    if qty<=0:
        print("quantity must be greater than 0.")
        return

    cart[item]= cart.get(item,0) + qty
    print("added", qty, item, "to cart")

def checkout(catalog,cart):
    if not cart:
        print("cart is empty")
        return

    subtotal =0
    for item,qty in cart.items():
        subtotal += catalog[item] * qty

    if subtotal>=200:
        discount=round(subtotal * 0.10,2)
    else:
        discount =0

    after_discount= subtotal-discount
    gst = round(after_discount *0.18,2)
    total= round(after_discount +gst,2)

    print("\n -- receipt --")
    for item, qty in cart.items():
        print(item,"x", qty,"=", catalog[item]*qty)
    print("subtotal:", subtotal)
    print("disscount:", discount)
    print("gst:", gst)
    print("total:", total)

    order ={
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "items":cart,
        "subtotal":subtotal,
        "discount":discount,
        "gst": gst,
        "total": total
    }

    orders = load_json_safe(ORDERS_FILE, [])
    orders.append(order)
    save_json(ORDERS_FILE, orders)
    print("orders saved to orders.json")

    cart.clear()

def main():
    catalog=load_json_safe(CATALOG_FILE, {})
    if not catalog:
        print("error")
        return

    cart ={}

    while True:
        print("\n order engine v2.5")
        print("1. show catalog")
        print("2. add item")
        print("3. checkout")
        print("4. view order history")
        print("5. sales report")
        print("6. exit")

        choice = input("enter your choice:").strip()

        if choice == "1":
            show_catalog(catalog)
        elif choice=="2":
            add_item(catalog, cart)
        elif choice=="3":
            checkout(catalog,cart)
        elif choice=="4":
            view_history(ORDERS_FILE)
        elif choice=="5":
            sales_report(ORDERS_FILE)
        elif choice=="6":
            print("goodbye!")
            break
        else:
            print("invalid choice. please enter between given choices.")

if __name__ == "__main__":
    main()
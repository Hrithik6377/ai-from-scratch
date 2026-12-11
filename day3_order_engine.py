catalog = {
    "cola": 40,
    "sprite": 38,
    "maaza": 35,
    "water": 20,
    "soda": 25,
}

def show_catalog(catalog):
    for item, price in catalog.items():
        print(f"{item.title()}: Rs {price}")


def add_item(catalog, cart):
    item = input("enter item name: ").strip().lower()

    if item not in catalog:
        print("item not found")
        return
    
    try:
        qty = int(input("enter quantity: ").strip())
    except ValueError:
        print("invalid quantity")
        return

    if qty<=0:
        print("quantity must be greater than 0. ")
        return

    cart[item] = cart.get(item, 0) + qty
    print(f"Added {qty} x {item.title()} to cart.")

def calc_bill(catalog, cart):
    subtotal = 0
    for item, qty in cart.items():
        subtotal += catalog[item] * qty

    if subtotal>=500:
        discount = round(subtotal * 0.10, 2)
    else:
        discount =0

    after_discount = subtotal - discount
    gst = round(after_discount *0.18, 2)
    total = round(after_discount +gst, 2)

    return subtotal, discount, gst, total

def checkout(catalog,cart):
    if not cart:
        print("cart empty")
        return

    for item, qty in cart.items():
        price = catalog[item]
        line_total = price *qty
        print(f"{item.title()} x {qty} = Rs {line_total}")

    subtotal, discount, gst, total = calc_bill(catalog, cart)
    unique_items =set(cart.keys())

    print(f"Unique items ordered ({len(unique_items)}): {unique_items}")
    print(f"Subtotal: Rs {subtotal}")
    print(f"Discount (10% on Rs 500+): -Rs {discount}")
    print(f"GST (18%): +Rs {gst}")
    print(f"Final Total: Rs {total}")

    cart.clear()
    print("Order complete! Cart cleared.")


def main():
    cart = {}

    while True:
        print("\nOrder Engine")
        print("1. Show Catalog")
        print("2. Add Item")
        print("3. Checkout")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1" :
            show_catalog(catalog)
        elif choice == "2":
            add_item(catalog, cart)
        elif choice == "3":
            checkout(catalog, cart)
        elif choice == "4":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
        
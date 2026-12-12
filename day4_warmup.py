stock = {
    "cola" : 10,
    "sprite" : 8,
    "maaza" : 5
}

def add_stock(stock):
    item = input("enter the item to restock: ").strip().lower()

    try:
        qty = int (input("enter quantity to add: ").strip())
    except ValueError:
        print("invalid number. please enter a whole number. ")
        return

    if qty<=0:
        print("quantity must be gretaer than 0. ")
        return

    stock[item] = stock.get(item, 0) + qty
    print("updated stock: ", stock)

add_stock(stock)

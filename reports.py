from storage import load_json_safe

def view_history(orders_file):
    orders = load_json_safe(orders_file, [])
    if not orders:
        print("\n no past orders")
        return

    print("\n ---- order history ---- ")
    count = 1
    grand_total =0

    for order in orders:
        print(count, "|", order["timestamp"], "| Items:", order['items'], "| Total Rs.", order["total"])
        grand_total += order["total"]
        count += 1

    print("total orders:", len(orders), "| cumulative sales Rs.", round(grand_total, 2))

def sales_report(orders_files):
    orders = load_json_safe(orders_files, [])
    if not orders:
        print("\n no past orders to analyse.")
        return

    biggest_order= orders[0]
    total_revenue = 0
    for order in orders:
        total_revenue += order["total"]
        if order["total"]>biggest_order["total"]:
            biggest_order=order

    drink_totals = {}
    for order in orders:
        for drink, qty in order["items"].items():
            drink_totals[drink]= drink_totals.get(drink, 0) +qty

    best_drink=""
    best_qty =0
    for drink, qty in drink_totals.items():
        if qty> best_qty:
            best_drink=drink
            best_qty = qty

    print("\n -- sales report -- ")
    print("total orders:", len(orders))
    print("total revenue: Rs. ",round(total_revenue,2))
    print("highest bill: Rs. ", biggest_order["total"],biggest_order["timestamp"])
    print("bottles sold:", drink_totals)
    print("best selling drink: ", best_drink, "-", best_qty,"bottles")
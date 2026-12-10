items = int(input("enter number of items: "))
price = float(input("enter the price of item: "))


if items <= 0 or price <= 0:
    print("error")
else:
    sub_total = items * price
    if sub_total >= 5000:
        discount = sub_total * 0.10
        final_total = sub_total - discount
        print("final price after discount is: ", final_total)
    elif sub_total >= 2000:
        discount = sub_total * 0.05
        final_total = sub_total - discount
        print("final price after discount is: ", final_total)
    else:
        print("final price is: ", sub_total)

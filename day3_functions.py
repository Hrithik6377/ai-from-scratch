# def hello_function():
#     return 'hello'

# print(hello_function())








# def hello_function(car,colour="red"):
#     return "{}, is in {}" . format(car, colour)
# print(hello_function("BMW", "blue"))










# def student_info(*args, **kwargs):
#     print(args)
#     print(kwargs)

# course =["english", "maths"]
# info={"name": "John", "age": 22}

# student_info(*course, **info)  




















# def calc_total(price, qty, tax_rate=0.18):
#     total = price * qty * (1 + tax_rate)
#     return total


# def apply_discount(amount, percent=0):
#     if percent <= 0:
#         return amount 
#     else:
#         discount = amount * (percent / 100)
#         return amount - discount

# def order_stats(*amounts):
#     if len(amounts) == 0:
#         return (0, 0)
#     total=sum(amounts)
#     average=total/len(amounts)
#     return (total, round(average, 2))

# def create_record(name, **details):
#     record = {"name": name}
#     record.update(details)
#     return record

  



# print(calc_total(100, 2))              # 236.0
# print(calc_total(100, 2, 0.05))        # 210.0
# print(apply_discount(500, 10))         # 450.0
# print(apply_discount(500))             # 500

# bill=calc_total(240, 3)
# final_bill=apply_discount(bill, 10)
# print(round(final_bill, 2))

# total, avg= order_stats(120, 240, 360)
# print("Total: ", total)                 # Total: 720
# print("Average: ", avg)                 # Average: 240.0
# print(order_stats())                      # (0, 0)

# driver = create_record("John Doe", age=30, license="B12345")
# print(driver)                        



















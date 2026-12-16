# age = 20
# age_next_year = age + 1
# print("net year you will be",age_next_year)

# while True:
#     raw = input("Enter your age:")
#     try:
#         age = int(raw)
#     except ValueError:
#         print("please type your name in digits")
#         continue
#     if age < 0 or age > 120:
#         print("age must be between 0 and 120.")
#         continue
#     break
# print(f"Age accepted: {age}")

items_name =input(str("Enter the items name"))
price = float(input(str("Enter the price of the item")))
quantity = int(input(str("Enter the quantity of the item")))
print(f"{items_name}:{price * quantity}")

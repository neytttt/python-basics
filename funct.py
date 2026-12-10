
items: list[dict] = [
    {"name": "Laptop", "price": 1200.00},
    {"name": "Mouse", "price": 25.00}
]

while True:
    print("Items:")
    for item in items:
        print(f"{item['name']}: ${item['price']:.2f}")
    
    choice = input("Do you want to add a new item? (yes/no): ")
    if choice.lower() == "yes":
        name = input("Enter the name of the item: ")
        price = float(input("Enter the price of the item: "))
        items.append({"name": name, "price": price})
    else:
        break



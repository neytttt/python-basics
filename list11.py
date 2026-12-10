items: list[dict] = [
    {"name": "Notebook", "price": 2.50},
    {"name": "Pen", "price": 1.20}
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

user_data: list[dict] = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25}
]

while True:
    print("User Data:")
    for user in user_data:
        print(f"{user['name']}: {user['age']} years old")
    
    choice = input("Do you want to add a new user? (yes/no): ")
    if choice.lower() == "yes":
        name = input("Enter the name of the user: ")
        age = int(input("Enter the age of the user: "))
        user_data.append({"name": name, "age": age})
    else:
        break
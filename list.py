expenses: list[dict] = [
    {"name", "Coffee", "price", 4.50},
    {"name", "Tea", "price", 3.50}
]

while True:
    print("Expenses:")
    for expense in expenses:
        print(f"{expense['name']}: ${expense['price']:.2f}")
    
    choice = input("Do you want to add a new expense? (yes/no): ")
    if choice.lower() == "yes":
        name = input("Enter the name of the expense: ")
        price = float(input("Enter the price of the expense: "))
        expenses.append({"name": name, "price": price})
    else:
        break
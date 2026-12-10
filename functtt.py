#EXERCISE 1 FUNCTIONS

def calculate(price: float, is_member: bool) -> float:
    if 0 >= price:
        raise ValueError("Price must be greater than zero.")
    if is_member:
        price *= 0.90  # Apply 10% discount for members
    return price

try:
    price = float(input("Enter the price of the item: "))
    is_member_input = input("Are you a member? (yes/no): ")
    is_member = is_member_input.lower() == "yes"
    final_price = calculate(price, is_member)
    print(f"Final price: ${final_price:.2f}")
except ValueError as err:
    print(f"Input error: {err}")







   



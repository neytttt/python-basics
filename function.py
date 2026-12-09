def calculate_pay(hours: float, rate: float) -> float:
    if hours < 0 or rate < 0:
        raise ValueError("Hours and rate must be non-negative.")
    return round(hours * rate, 2)

try:
    hours = float(input("Hours worked: "))
    rate = float(input("Hourly rate: "))
    pay = calculate_pay(hours, rate)    
    print(f"Pay: ${pay:.2f}")
except ValueError as err:
    print(f"Input error: {err}")
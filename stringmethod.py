"""
name = input("Enter your name: ").strip().title()

first, last = name.split(" ")

print(f"Hello, {last}!")      


x = float(input("Enter a number: "))
y = float(input("Enter a number: "))

print(round(x + y, 2))
"""


def hello(to = "WHAT CAN I HELP?"):
    print(f"Hello, {to}!")

hello()
name = input("Enter your name: ").strip().title()
hello(name)


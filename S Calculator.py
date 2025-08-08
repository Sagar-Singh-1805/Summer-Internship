def calculate():
    x = float(input("Enter first number: "))
    y = float(input("Enter second number: "))
    op = input("Choose operation (+, -, *, /): ")
    if op == "+":
        print(f"Result: {x + y}")
    elif op == "-":
        print(f"Result: {x - y}")
    elif op == "*":
        print(f"Result: {x * y}")
    elif op == "/":
        if y != 0:
            print(f"Result: {x / y}")
        else:
            print("Error: Division by zero!")
    else:
        print("Invalid operation.")

calculate()
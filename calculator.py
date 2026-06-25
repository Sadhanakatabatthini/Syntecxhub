def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error! Cannot divide by zero."
    return a / b


def show_menu():
    print("\n===== SIMPLE CALCULATOR =====")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Clear")
    print("6. Exit")


result = 0

while True:

    show_menu()

    choice = input("Enter your choice: ")

    if choice == '6':
        print("Thank you for using Calculator!")
        break

    elif choice == '5':
        result = 0
        print("Calculator Cleared!")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

    except ValueError:
        print("Invalid input! Enter numbers only.")
        continue

    if choice == '1':
        result = add(num1, num2)

    elif choice == '2':
        result = subtract(num1, num2)

    elif choice == '3':
        result = multiply(num1, num2)

    elif choice == '4':
        result = divide(num1, num2)

    else:
        print("Invalid Choice!")
        continue

    print("Result =", result)
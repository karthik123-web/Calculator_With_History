import math

# Functions for math operations
def add(num1, num2):
    return num1 + num2

def sub(num1, num2):
    return num1 - num2

def mul(num1, num2):
    return num1 * num2

def div(num1, num2):
    if num2 == 0:
        return "Error! Can't divide by 0"
    return num1 / num2

def power(num1, num2):
    return num1 ** num2

def sqrt(num):
    if num < 0:
        return "Error! Negative number"
    return math.sqrt(num)

# Save calculation to history file with UTF-8 encoding
def save_history(entry):
    with open("history_file.txt", "a", encoding="utf-8") as f:
        f.write(entry + "\n")

# Show history
def show_history():
    print("\n--- History ---")
    try:
        with open("history_file.txt", "r", encoding="utf-8") as f:
            data = f.read()
            if data.strip() == "":
                print("No history yet.")
            else:
                print(data)
    except FileNotFoundError:
        print("No history file found.")

# Main program loop
while True:
    print("\n--- Simple Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Square Root")
    print("7. View History")
    print("8. Exit")

    choice = input("Enter your choice (1-8): ")

    if choice in ['1','2','3','4','5']:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Please enter a number!")
            continue

        if choice == '1':
            res = add(num1, num2)
            op = f"{num1} + {num2} = {res}"
        elif choice == '2':
            res = sub(num1, num2)
            op = f"{num1} - {num2} = {res}"
        elif choice == '3':
            res = mul(num1, num2)
            op = f"{num1} * {num2} = {res}"
        elif choice == '4':
            res = div(num1, num2)
            op = f"{num1} / {num2} = {res}"
        elif choice == '5':
            res = power(num1, num2)
            op = f"{num1} ^ {num2} = {res}"

        print("Result:", res)
        save_history(op)
        print("Saved to history!")

    elif choice == '6':
        try:
            num = float(input("Enter number: "))
        except ValueError:
            print("Please enter a number!")
            continue
        res = sqrt(num)
        op = f"√{num} = {res}"
        print("Result:", res)
        save_history(op)
        print("Saved to history!")

    elif choice == '7':
        show_history()

    elif choice == '8':
        print("Bye! Calculator closed.")
        break

    else:
        print("Invalid choice. Try again!")

    cont = input("Do you want to continue? (yes/no): ").lower()
    if cont != "yes":
        print("Bye! Calculator closed.")
        break
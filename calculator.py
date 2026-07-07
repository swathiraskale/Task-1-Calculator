print("=" * 40)
print("      SIMPLE CALCULATOR")
print("=" * 40)

# First Number Input
while True:
    try:
        num1 = float(input("Enter First Number: "))
        break
    except ValueError:
        print("Please enter a valid number!")

# Second Number Input
while True:
    try:
        num2 = float(input("Enter Second Number: "))
        break
    except ValueError:
        print("Please enter a valid number!")

print("\nChoose an Operation")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("\nEnter your choice (1-4): ")

if choice == "1":
    result = num1 + num2
    print(f"\nResult: {num1} + {num2} = {result}")

elif choice == "2":
    result = num1 - num2
    print(f"\nResult: {num1} - {num2} = {result}")

elif choice == "3":
    result = num1 * num2
    print(f"\nResult: {num1} * {num2} = {result}")

elif choice == "4":
    if num2 != 0:
        result = num1 / num2
        print(f"\nResult: {num1} / {num2} = {result}")
    else:
        print("\nError: Division by zero is not allowed!")

else:
    print("\nInvalid Choice! Please enter a number from 1 to 4.")

print("\nThank You for Using the Calculator!")
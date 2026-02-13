# Simple Calculator Project

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Choose operation")
print("+ for Addition")
print("- for Subtraction")
print("* for Multiplication")
print("/ for Division")

choice = input("Enter your choice: ")

if choice == "+":
    print("Result:", num1 + num2)
elif choice == "-":
    print("Result:", num1 - num2)
elif choice == "*":
    print("Result:", num1 * num2)
elif choice == "/":
    print("Result:", num1 / num2)
else:
    print("Invalid choice")

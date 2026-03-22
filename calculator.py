def calculator(num1,op, num2):
    if op == "+":
        return (num1 + num2)
    elif op == "-":
        return (num1 - num2)
    elif op == "*":
        return (num1 * num2)
    elif op == "/":
        if num2 != 0:
            return (num1 / num2)
        else:
            return ("Error: Division by zero is not allowed.")
    else:
        return ("Error: Invalid operator. Please use +, -, *, or /.")

if __name__ == "__main__":
    print("Welcome to the Simple Calculator!")
    while True:
        num1 = float(input("Enter the first number: "))
        op = input("Enter the operator (+, -, *, /): ")
        if op.strip().lower() == 'exit':
            print("Exiting the calculator. Goodbye!")
            break
        num2 = float(input("Enter the second number: "))
        calculator(num1, op, num2)


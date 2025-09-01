#!/usr/bin/env python3

def calculator():
    print("Simple Calculator")
    print("-" * 16)
    
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
        print("\nAvailable operations:")
        print("+ : Addition")
        print("- : Subtraction")
        print("* : Multiplication")
        print("/ : Division")
        
        operation = input("\nEnter operation (+, -, *, /): ").strip()
        
        if operation == '+':
            result = num1 + num2
            print(f"\n{num1} + {num2} = {result}")
        elif operation == '-':
            result = num1 - num2
            print(f"\n{num1} - {num2} = {result}")
        elif operation == '*':
            result = num1 * num2
            print(f"\n{num1} * {num2} = {result}")
        elif operation == '/':
            if num2 == 0:
                print("\nError: Cannot divide by zero!")
            else:
                result = num1 / num2
                print(f"\n{num1} / {num2} = {result}")
        else:
            print(f"\nError: Invalid operation '{operation}'")
    
    except ValueError:
        print("\nError: Please enter valid numbers!")
    except KeyboardInterrupt:
        print("\n\nCalculator closed.")

if __name__ == "__main__":
    calculator()

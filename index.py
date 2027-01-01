def calculator():
    print("===== PYTHON CALCULATOR =====")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")
    print("6. Exit")

    while True:
        choice = input("\nChoose an operation (1-6): ")

        if choice == "6":
            print("Calculator closed. bubbye!")
            break

        if choice not in ["1", "2", "3", "4", "5"]:
            print("Invalid choice! Try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == "1":
                result = num1 + num2
            elif choice == "2":
                result = num1 - num2
            elif choice == "3":
                result = num1 * num2
            elif choice == "4":
                if num2 == 0:
                    print("Error: Cannot divide by zero!")
                    continue
                result = num1 / num2
            elif choice == "5":
                if num2 == 0:
                    print("Error: can not do this!")
                    continue
                result = num1 % num2

            print("Result:", result)

        except ValueError:
            print("Please enter valid numbers!")

calculator()    
        
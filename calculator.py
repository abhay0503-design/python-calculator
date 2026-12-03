while True:
    first_input = input("Enter first integer (or q to quit): ").strip()
    if first_input == "q":
        print("Goodbye!")
        break

    try:
        num_1 = int(first_input)
        num_2 = int(input("Enter second integer: "))
    except ValueError:
        print("Error: Enter an integer, such as 7 or -3.")
        continue

    operation = input("Choose an operator (+, -, *, /): ").strip()

    if operation == "+":
        total = num_1 + num_2
        print(f"The sum of integer 1 and 2 is: {total}")
    elif operation == "-":
        difference = num_1 - num_2
        print(f"The subtraction of integer 1 and 2 is: {difference}")
    elif operation == "*":
        product = num_1 * num_2
        print(f"The product of integer 1 and 2 is: {product}")
    elif operation == "/":
        if num_2 == 0:
            print("Error: Cannot divide by zero.")
            continue
        quotient = num_1 / num_2
        print(f"The quotient of integer 1 and 2 is: {quotient}")
    else:
        print("Error: Unsupported operator. Choose +, -, *, or /.")

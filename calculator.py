def calculate(first: float, operator: str, second: float) -> float:
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator == "*":
        return first * second
    if operator == "/":
        if second == 0:
            raise ValueError("Cannot divide by zero.")
        return first / second
    if operator == "//":
        if second == 0:
            raise ValueError("Cannot divide by zero.")
        return first // second
    if operator == "%":
        if second == 0:
            raise ValueError("Cannot calculate a modulus with zero.")
        return first % second
    if operator == "**":
        return first**second
    raise ValueError(f"Unsupported operator: {operator}")


def main() -> None:
    print("Basic Calculator (+, -, *, /, //, %, **)")
    print("Enter q as the first number to quit.")

    while True:
        first_input = input("\nFirst number: ").strip()
        if first_input.lower() == "q":
            print("Goodbye!")
            return

        try:
            first = float(first_input)
        except ValueError:
            print("Please enter a valid number.")
            continue

        operator = input("Operator (+, -, *, /, //, %, **): ").strip()
        try:
            second = float(input("Second number: ").strip())
        except ValueError:
            print("Please enter a valid number.")
            continue

        try:
            result = calculate(first, operator, second)
        except ValueError as error:
            print(error)
            continue

        print(f"Result: {result:g}")


if __name__ == "__main__":
    main()

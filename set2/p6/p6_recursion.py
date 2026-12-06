# Name: Mark Joshua Verosil
# Section: IV-BSIT-A
# Activity: P6 - Recursion Toolkit
# Date: December 4, 2026


# 1. FACTORIAL
# Example: 5! = 5 x 4 x 3 x 2 x 1 = 120
def factorial(n):
    # Base case: stop when n is 0 or 1
    if n <= 1:
        return 1
    # Recursive case: n times the factorial of the number before it
    return n * factorial(n - 1)


# 2. FIBONACCI
# Sequence: 0, 1, 1, 2, 3, 5, 8, ...
def fibonacci(n):
    # Base cases: the first two numbers are 0 and 1
    if n == 0:
        return 0
    if n == 1:
        return 1
    # Recursive case: add the two numbers before it
    return fibonacci(n - 1) + fibonacci(n - 2)


# 3. SUM OF NUMBERS
# Example: sum of 1 to 4 = 1 + 2 + 3 + 4 = 10
def sum_numbers(n):
    # Base case: the sum of nothing is 0
    if n == 0:
        return 0
    # Recursive case: n plus the sum of the numbers before it
    return n + sum_numbers(n - 1)


# 4. RECURSIVE SEARCH
# Checks if a target is inside a list
def search(items, target):
    # Base case 1: the list is empty, so the target was not found
    if len(items) == 0:
        return False
    # Base case 2: the first item is the target
    if items[0] == target:
        return True
    # Recursive case: search the rest of the list (without the first item)
    return search(items[1:], target)


# MAIN PROGRAM
def main():
    while True:
        print("\n===== P6: RECURSION TOOLKIT =====")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of Numbers")
        print("4. Recursive Search")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            number = input("Enter a non-negative number: ")
            # isdigit() checks that the input is a whole number (0, 1, 2, ...)
            if number.isdigit():
                print("Factorial:", factorial(int(number)))
            else:
                print("Please enter a whole number that is 0 or higher.")

        elif choice == "2":
            number = input("How many Fibonacci terms do you want? ")
            if number.isdigit() and int(number) > 0:
                count = int(number)
                print("Fibonacci sequence:")
                # Print each term, one after the other
                for i in range(count):
                    print(fibonacci(i), end=" ")
                print()
            else:
                print("Please enter a whole number greater than 0.")

        elif choice == "3":
            number = input("Enter a non-negative number: ")
            if number.isdigit():
                print("Sum:", sum_numbers(int(number)))
            else:
                print("Please enter a whole number that is 0 or higher.")

        elif choice == "4":
            # split() turns "1 2 3" into the list ["1", "2", "3"]
            items = input("Enter numbers separated by spaces: ").split()
            target = input("Enter the number to search for: ")

            if search(items, target):
                print(target, "was found in the list.")
            else:
                print(target, "was not found in the list.")

        elif choice == "5":
            print("Thank you for using the Recursion Toolkit!")
            break

        else:
            print("Invalid choice. Please select 1-5.")


# Run the program
main()
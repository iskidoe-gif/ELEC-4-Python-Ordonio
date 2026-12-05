## Jonathan L. Ordonio
# IV-BSIT-V
# P6: Recursion Toolkit
# Dec. 4, 2026

#base case: if n is less than or equal to 1, return 1
# recursive call: Multiply n by the factorial of (n - 1)
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

#base case: if n is less than or equal to 0, return 0 and if n is equal to 1, return 1
# recursive case: return the sum of fibonacci(n - 1) and fibonacci(n - 2)
def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

#base case: if n is equal to 0, return 0
#recursive case: return n plus the sum of numbers from (n - 1)
def sum_of_numbers(n):
    if n == 0:
        return 0
    return n + sum_of_numbers(n - 1)

# Base case: If the list is empty, return False.
# Recursive case: If the first item matches the target, return True;
# otherwise, recursively search the remaining items.
def search(items, target):
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


#base case: If the current index is greater than or equal to n, return.
#recursive case: Print the fibonacci of the current index and call the function with the next index
def display_fibonacci(n,current=0):
    if current >= n:
        return
    print(fibonacci(current), end=" ")
    display_fibonacci(n, current + 1)


# Main Menu
while True:
    print("\n===== RECURSION TOOLKIT =====")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of Numbers")
    print("4. Recursive Search")
    print("5. Exit")

    choice = input("\nChoose a function (1-5): ")

    if choice == "1":
        try:
            n = int(input("Enter a positive number: "))
            if n <= 0:
                print("Please enter a positive number.")
            else:
                print(f"Factorial of {n} = {factorial(n)}")
        except ValueError:
            print("Invalid input! Please enter an integer.")

    elif choice == "2":
        try:
            n = int(input("Enter the number of Fibonacci terms: "))
            if n <= 0:
                print("Please enter a positive number.")
            else:
                print(f"First {n} Fibonacci terms:")
                display_fibonacci(n)
                print()
        except ValueError:
            print("Invalid input! Please enter an integer.")

    elif choice == "3":
        try:
            n = int(input("Enter a positive number: "))
            if n <= 0:
                print("Please enter a positive number.")
            else:
                print(f"Sum from 1 to {n} = {sum_of_numbers(n)}")
        except ValueError:
            print("Invalid input! Please enter an integer.")

    elif choice == "4":
        items = input("Enter list items separated by spaces: ").split()
        target = input("Enter the value to search for: ")

        result = search(items, target)

        print(f"List: {items}")
        print(f"Search for '{target}': {result}")

    elif choice == "5":
        print("Thank you for using the Recursion Toolkit!")
        break

    else:
        print("Invalid choice! Please select from 1 to 5.")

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

# factorial_result = factorial(5)
# print(factorial_result)

#base case: if n is less than or equal to 0, return 0 and if n is equal to 1, return 1
# recursive case: return the sum of fibonacci(n - 1) and fibonacci(n - 2)
def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

# fibonacci_result = fibonacci(10)
# print(fibonacci_result)


#base case: if n is equal to 0, return 0
#recursive case: return n plus the sum of numbers from (n - 1)

def sum_of_numbers(n):
    if n == 0:
        return 0
    return n + sum_of_numbers(n - 1)

# sum_of_numbers_result = sum_of_numbers(9)
# print(sum_of_numbers_result)

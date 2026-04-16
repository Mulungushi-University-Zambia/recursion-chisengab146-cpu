def recursive_factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n == 0:          # Base case
        return 1
    return n * recursive_factorial(n - 1)   # Recursive case


def recursive_fibonacci(n):
    if n < 0:
        raise ValueError("Fibonacci is not defined for negative numbers.")
    if n == 0:          # Base case
        return 0
    if n == 1:          # Base case
        return 1
    return recursive_fibonacci(n - 1) + recursive_fibonacci(n - 2)   # Recursive case


# Main program
print("=== ICT102 Recursion - Factorial and Fibonacci ===")
try:
    num = int(input("\nEnter a non-negative integer (n): "))
    
    if num < 0:
        print("Invalid input: Negative numbers are not allowed.")
    else:
        fact_result = recursive_factorial(num)
        fib_result = recursive_fibonacci(num)
        
        print(f"\n✅ Factorial of {num} is: {fact_result}")
        print(f"✅ Fibonacci of {num} is: {fib_result}")
        
except ValueError:
    print("Invalid input: Please enter a valid integer.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
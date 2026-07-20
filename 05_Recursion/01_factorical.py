"""
Question 1: Recursion - Factorial

Problem Statement:
Write a recursive function to calculate the factorial of a given positive integer n.
Must handle the base case where 0! = 1, and handle invalid negative inputs.

    Constraints: 1. You must solve this using recursion (do not use a for or while loop).
                  2. Handle the mathematical rule that 0! = 1.
                  3. Handle negative numbers as well.

    Output format: Integer or string

Theory:
- Recursion eliminates loops by having the function call itself.
- Every recursive function must have a Base Case (to stop) and a Recursive Step.
- n! = (n-1)!

Time Complexity: O(n) because we make n recursive calls.
Space Complexity: O(n) because each call adds a new frame to the memory stack.
"""

#---------------------------------------------------------------------------------------------

#Pythonic solution
def factorial(n: int) -> int:
    # Handling errors
    error_text = "Factorial for negative number is not mathematically undefined"
    if n < 0:
        return error_text
    # Base case for 0 and 1
    if n == 0 or n == 1:
        return 1
    # Recursive step
    return  n * factorial(n-1)

# ---------------------------------------------------------
# Test Cases
# ---------------------------------------------------------
if __name__ == "__main__":
    numbers = [2,     #Expected: 2
               3,     #Expected: 6
               5,     #Expected: 120
               -1,    #Expected: Factorial for negative number is not mathematically undefined
               0      #Expected: 1
               ]
    for n in numbers:
        if n<0:
            print(f"{factorial(n)}")
        else:
            print(f"Factorial of {n} is {factorial(n)}")
"""
Question 1: Math and Logic - Prime Number Checker

Problem Statement:
Write a function that checks if a given integer is a prime number. Optimize 
the solution to run in O(√n) time complexity.

    Constraints: 1. Numbers less than or equal to 1 are not prime.
                 2. You must optimize the loop to run in O(sqrt{n}) time complexity.

    Output format: Boolean

Theory:
- A prime number has no positive divisors other than 1 and itself.
- If a number n is not prime, it can be factored into two factors a and b. 
- At least one of those factors must be less than or equal to the square root of n. 
- Therefore, we only need to check for divisors up to the square root of n.

Time Complexity: O(√n) because we only loop up to the square root of n.
Space Complexity: O(1) as we only store a few integer variables in memory.
"""

#-----------------------------------------------------------------------------------------

#Pythonic solution
def is_prime(n: int) -> bool:
    # Handling edge case
    if n <= 1:
        return False
    # Calculating sqrt and converting to integer because range throw error with decimal.
    limit =  int(n**0.5)
    for i in range (2, limit+1):
        if n%i == 0:
            return False
        
    return True

# ---------------------------------------------------------
# Test Cases
# ---------------------------------------------------------
if __name__ == "__main__":
    numbers = [0,   # Expected: False
               5,   # Expected: True
               23,  # Expected: True
               80   # Expected: False
               ]
    
    for i in numbers:
        print(f"{i} is prime or not ? {is_prime(i)}")
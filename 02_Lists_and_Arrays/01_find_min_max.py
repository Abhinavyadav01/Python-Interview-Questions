"""
Question 1: Lists and Arrays - Find Min and Max

Problem Statement:
Write a function that finds both the minimum and maximum elements in an array 
in a single pass (using single loop) without using built-in min() or max() functions.

   Constraints: 1. Do not use min(nums) or max(nums).
                2. Do not sort the list.
                3. Handle the edge case gracefully if the list is empty by returning None.

    Output format: Return a tuple (min, max) if the list is not empty, otherwise return None.

Theory:
- Lists in Python are dynamic arrays. Searching them element by element is a "linear scan".
- Time Complexity: O(N) because we look at each element in the list exactly once.
- Space Complexity: O(1) because we only create two tracking variables (min_val, max_val), 
  regardless of how huge the input list is.
"""

#----------------------------------------------------------------------------------------------------

#Pythonic solution
def find_min_max(num: list[int]) -> tuple[int, int] | None:
    if not num:
        return None
    
    min_num = num[0]
    max_num = num[0]

    for n in num[1:]:
        if n < min_num:
            min_num = n
        if n > max_num:
            max_num = n

    return min_num, max_num

# ---------------------------------------------------------
# Test Cases
# ---------------------------------------------------------
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [3, 2, 1, 56, 10000, 167], #Expected: (1, 10000)
        [7],                       #Expected: (7, 7)
        [],                        #Expected: None
        [-1,-2, -3, -4, -5],       #Expected: (-5, -1)
        [0, 0]                     #Expected: (0, 0)
    ]

    for i, test in enumerate(test_cases):
        result = find_min_max(test)
        print(f"Test Case {i+1}: Input: {test} => Min and Max: {result}")
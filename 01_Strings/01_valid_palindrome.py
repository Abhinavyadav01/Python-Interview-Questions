"""
Question 1: Strings - Valid Palindrome

Problem Statement:
Write a function that checks if a given string is a palindrome (reads the same 
forward and backward), ignoring case and non-alphanumeric characters.

    Constraint: You must ignore all non-alphanumeric characters (like spaces and punctuation) 
                and treat uppercase and lowercase letters as the same.

    Output format: Return True if the string is a palindrome, otherwise return False.

Theory:
- Strings in Python are immutable. 
- `isalnum()` is a built-in string method that checks if characters are alphanumeric (a-z, 0-9).
- List comprehensions provide a fast, memory-efficient way to filter and transform data in one line.
- Slicing `[::-1]` is highly optimized in Python (executed in C) and is the most "Pythonic" way to reverse sequences.

Time Complexity: O(N) where N is the length of the string.
Space Complexity: O(N) because we create new lists/strings in memory.
"""

#----------------------------------------------------------------------------------------------------

# General solution (try learning the habit of writing general solutions first, but must learn optimizing for Pythonic solutions later)
def is_palindrome(user_input):
    list1 = [char.lower() for char in user_input if char.isalnum()]
    list2 = list1[::-1]
    return list1 == list2

user_input = input("Enter a string: ")
print(is_palindrome(user_input))

#---------------------------------------------------------------------------------------------------

# Pythonic solution
def is_palindrome(s: str) -> bool:
    # Step 1: char.isalnum() filters and keep only alphanumeric characters
    # and char.lower() converts everything to lowercase
    # This creates a list of valid characters
    cleaned_chars = [char.lower() for char in s if char.isalnum()]
    
    # Step 2: Compare the list to its reverse
    # cleaned_chars[::-1] creates a reversed copy in memory and return gives boolean result
    # The evaluation natively returns True or False
    return cleaned_chars == cleaned_chars[::-1]

# ---------------------------------------------------------
# Test Cases
# ---------------------------------------------------------
if __name__ == "__main__": # __name__ == "__main__" lets us run the test cases only when this script is executed directly, not when imported as a module.
    # Test 1: Standard palindrome with punctuation
    test_1 = "A man, a plan, a canal: Panama"
    print(f"Test 1 ('{test_1}'): {is_palindrome(test_1)}")  # Expected: True

    # Test 2: Non-palindrome
    test_2 = "race a car"
    print(f"Test 2 ('{test_2}'): {is_palindrome(test_2)}")  # Expected: False

    # Test 3: Edge case (empty or spaces)
    test_3 = " "
    print(f"Test 3 ('{test_3}'): {is_palindrome(test_3)}")  # Expected: True
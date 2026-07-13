"""
Question 1: Hashmaps and Sets - Character Frequency

Problem Statement:
Write a function that takes a string and returns a dictionary containing 
the frequency of each character.

    Constraints: 1. Case matters ('A' and 'a' are different characters).
                 2. Exclude spaces and punctuation in your count.

    Output format: Return a dictionary

Theory:
- Python dictionaries are implemented as hash tables. 
- Lookups, insertions, and updates in a dictionary take O(1) average time.
- The `.get(key, default_value)` method is a highly Pythonic way to handle 
  missing keys without throwing a KeyError or needing an if/else block.

Time Complexity: O(N) where N is the length of the string, as we iterate once.
Space Complexity: O(U) where U is the number of unique characters stored in the dictionary.
"""

#---------------------------------------------------------------------------------------------

#Pythonic solution
def char_frequency(s: str) -> dict[str, int]:
    count: dict[str, int] = {}

    for char in s:
        if char.isalnum():
            if char in count:
                count[char] += 1
            else:
                count[char] = 1
    return count

# ---------------------------------------------------------
# Test Cases
# ---------------------------------------------------------
if __name__ == "__main__":
    test_string = ["hello world",   # Expected: {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}
                   "aA",            # Expected: {'a': 1, 'A': 1}
                   "2305",          # Expected: {'2': 1, '3': 1, '0': 1, '5': 1}
                   ""               # Expected: {}
                   ]
    for word in test_string:
        print(f"Character frequency in '{word}': {char_frequency(word)}")
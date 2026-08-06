"""
Question 1: Matrices - Diagonal Sum

Problem Statement:
Given a square matrix, return the sum of its main diagonal elements (top-left 
to bottom-right) in a single pass.
     
     Constraints: 1. Do it in a single loop (Time Complexity $O(N)$, where $N$ is the number of rows).
                  2. If the matrix is empty [], return 0.

Theory:
- A matrix in Python is represented as a List of Lists.
- The main diagonal of a square matrix shares the exact same row and column 
  index (e.g., matrix[0][0], matrix[1][1], matrix[i][i]).

Time Complexity: O(N) where N is the number of rows (we only loop N times).
Space Complexity: O(1) as we only use a single integer variable for tracking.
"""

#---------------------------------------------------------------------------------------------------

#Pythonic solution
def diagonal_sum(matrix: list[list[int]]) -> int:
    # row length of matrix
    row_len = len(matrix)
    n = 0
    diagonal_sum = 0
    while(n<row_len):
        # [n][n] because at diagonal row and col values are same
        diagonal_sum += matrix[n][n]
        n += 1

    return diagonal_sum

# ---------------------------------------------------------
# Test Cases
# ---------------------------------------------------------
if __name__ == "__main__":
    matrix = [
               [1,2,3,4],
               [5,6,7,8],      #Expected: Diagonal sum of matrix is 34
               [9,10,11,12],
               [13,14,15,16]
             ]
    print(f"Diagonal sum of matrix is {diagonal_sum(matrix)}")
# Category: algorithms
# Level: Hard
# Percent: 78.95433%



# The n-queens puzzle is the problem of placing n queens on an n x n chessboard such that no two queens attack each other.
# 
# Given an integer n, return the number of distinct solutions to the n-queens puzzle.
# 
#  
# Example 1:
# 
# Input: n = 4
# Output: 2
# Explanation: There are two distinct solutions to the 4-queens puzzle as shown.
# 
# 
# Example 2:
# 
# Input: n = 1
# Output: 1
# 
# 
#  
# Constraints:
# 
# 
# 	1 <= n <= 9
# 
 

class Solution:
    def totalNQueens(self, n: int) -> int:
        cols = set()
        pos_diag = set()
        neg_diag = set()

        def backtrack(r):
            if r == n:
                return 1

            total = 0
            for c in range(n):
                if c in cols or (r + c) in pos_diag or (r - c) in neg_diag:
                    continue

                cols.add(c)
                pos_diag.add(r + c)
                neg_diag.add(r - c)

                total += backtrack(r + 1)

                cols.remove(c)
                pos_diag.remove(r + c)
                neg_diag.remove(r - c)

            return total

        return backtrack(0)

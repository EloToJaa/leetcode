# Category: algorithms
# Level: Medium
# Percent: 56.688763%



# Given an integer n, return the least number of perfect square numbers that sum to n.
# 
# A perfect square is an integer that is the square of an integer; in other words, it is the product of some integer with itself. For example, 1, 4, 9, and 16 are perfect squares while 3 and 11 are not.
# 
#  
# Example 1:
# 
# Input: n = 12
# Output: 3
# Explanation: 12 = 4 + 4 + 4.
# 
# 
# Example 2:
# 
# Input: n = 13
# Output: 2
# Explanation: 13 = 4 + 9.
# 
# 
#  
# Constraints:
# 
# 
# 	1 <= n <= 10⁴
# 
 

class Solution:
    def numSquares(self, n: int) -> int:
        dp = [float('inf')] * (n + 1)
        squares = []
        x = 1
        while x * x <= n:
            dp[x * x] = 1
            squares.append(x * x)
            x += 1
        
        for i in range(1, n + 1):
            if dp[i] == 1:
                continue
            for sq in squares:
                if i - sq <= 0:
                    break
                dp[i] = min(dp[i], dp[i - sq] + 1)
        
        return dp[n]

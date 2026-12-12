# Category: algorithms
# Level: Medium
# Percent: 42.042416%



# You are given an integer array matchsticks where matchsticks[i] is the length of the ith matchstick. You want to use all the matchsticks to make one square. You should not break any stick, but you can link them up, and each matchstick must be used exactly one time.
# 
# Return true if you can make this square and false otherwise.
# 
#  
# Example 1:
# 
# Input: matchsticks = [1,1,2,2,2]
# Output: true
# Explanation: You can form a square with length 2, one side of the square came two sticks with length 1.
# 
# 
# Example 2:
# 
# Input: matchsticks = [3,3,3,3,4]
# Output: false
# Explanation: You cannot find a way to form a square with all the matchsticks.
# 
# 
#  
# Constraints:
# 
# 
# 	1 <= matchsticks.length <= 15
# 	1 <= matchsticks[i] <= 10⁸
# 
 

class Solution:
    def makesquare(self, matchsticks: list[int]) -> bool:
        msum = sum(matchsticks)
        if msum % 4 > 0:
            return False
        size = msum // 4
        if max(matchsticks) > size:
            return False

        matchsticks.sort(reverse=True)
        sides = [0] * 4

        def dfs(i):
            if i == len(matchsticks):
                return True
            val = matchsticks[i]
            
            for j in range(4):
                if sides[j] + val <= size:
                    sides[j] += val
                    if dfs(i + 1):
                        return True
                    sides[j] -= val

                if sides[j] == 0:
                    break
            return False
        
        return dfs(0)

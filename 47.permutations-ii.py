# Category: algorithms
# Level: Medium
# Percent: 64.53301%



# Given a collection of numbers, nums, that might contain duplicates, return all possible unique permutations in any order.
# 
#  
# Example 1:
# 
# Input: nums = [1,1,2]
# Output:
# [[1,1,2],
#  [1,2,1],
#  [2,1,1]]
# 
# 
# Example 2:
# 
# Input: nums = [1,2,3]
# Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
# 
# 
#  
# Constraints:
# 
# 
# 	1 <= nums.length <= 8
# 	-10 <= nums[i] <= 10
# 
 

from collections import Counter


class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        cur = []
        res = []

        counter = Counter(nums)
        
        def dfs(i):
            if i == n:
                res.append(cur.copy())
                return
            
            for num in counter:
                if counter[num] == 0:
                    continue
                counter[num] -= 1
                cur.append(num)
                dfs(i + 1)
                cur.pop()
                counter[num] += 1

        dfs(0)
        return res

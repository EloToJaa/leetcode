# Category: algorithms
# Level: Medium
# Percent: 38.986893%



# Given an integer array nums and an integer k, return true if it is possible to divide this array into k non-empty subsets whose sums are all equal.
# 
#  
# Example 1:
# 
# Input: nums = [4,3,2,3,5,2,1], k = 4
# Output: true
# Explanation: It is possible to divide it into 4 subsets (5), (1, 4), (2,3), (2,3) with equal sums.
# 
# 
# Example 2:
# 
# Input: nums = [1,2,3,4], k = 3
# Output: false
# 
# 
#  
# Constraints:
# 
# 
# 	1 <= k <= nums.length <= 16
# 	1 <= nums[i] <= 10⁴
# 	The frequency of each element is in the range [1, 4].
# 
 

from collections import Counter


class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        nums_sum = sum(nums)
        if nums_sum % k > 0:
            return False
        sub_sum = nums_sum // k

        if max(nums) > sub_sum:
            return False
        
        counter = Counter(sorted(nums, reverse=True))
        keys = list(counter)

        def dfs(rem, start, cur):
            if rem == 1:
                return True
            if cur == sub_sum:
                return dfs(rem - 1, 0, 0)

            for i in range(start, len(keys)):
                num = keys[i]
                if counter[num] == 0 or cur + num > sub_sum:
                    continue
                counter[num] -= 1
                if dfs(rem, i, cur + num):
                    return True
                counter[num] += 1
                if cur == 0:
                    return False

            return False

        return dfs(k, 0, 0)


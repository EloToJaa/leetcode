# Category: algorithms
# Level: Medium
# Percent: 56.46041%



# Given an integer array of size n, find all elements that appear more than ⌊n / 3⌋ times.
# 
#  
# Example 1:
# 
# Input: nums = [3,2,3]
# Output: [3]
# 
# 
# Example 2:
# 
# Input: nums = [1]
# Output: [1]
# 
# 
# Example 3:
# 
# Input: nums = [1,2]
# Output: [1,2]
# 
# 
#  
# Constraints:
# 
# 
# 	1 <= nums.length <= 5 * 10⁴
# 	-10⁹ <= nums[i] <= 10⁹
# 
# 
#  
# Follow up: Could you solve the problem in linear time and in O(1) space?
 

class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        cand1, cand2 = None, None
        cnt1, cnt2 = 0, 0

        for x in nums:
            if x == cand1:
                cnt1 += 1
            elif x == cand2:
                cnt2 += 1
            elif cnt1 == 0:
                cand1, cnt1 = x, 1
            elif cnt2 == 0:
                cand2, cnt2 = x, 1
            else:
                cnt1 -= 1
                cnt2 -= 1

        cnt1 = cnt2 = 0
        for x in nums:
            if x == cand1:
                cnt1 += 1
            elif x == cand2:
                cnt2 += 1

        res = []
        if cnt1 > len(nums) // 3:
            res.append(cand1)
        if cnt2 > len(nums) // 3:
            res.append(cand2)
        return res

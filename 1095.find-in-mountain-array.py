# Category: algorithms
# Level: Hard
# Percent: 41.851887%



# (This problem is an interactive problem.)
# 
# You may recall that an array arr is a mountain array if and only if:
# 
# 
# 	arr.length >= 3
# 	There exists some i with 0 < i < arr.length - 1 such that:
# 	
# 		arr[0] < arr[1] < ... < arr[i - 1] < arr[i]
# 		arr[i] > arr[i + 1] > ... > arr[arr.length - 1]
# 	
# 	
# 
# 
# Given a mountain array mountainArr, return the minimum index such that mountainArr.get(index) == target. If such an index does not exist, return -1.
# 
# You cannot access the mountain array directly. You may only access the array using a MountainArray interface:
# 
# 
# 	MountainArray.get(k) returns the element of the array at index k (0-indexed).
# 	MountainArray.length() returns the length of the array.
# 
# 
# Submissions making more than 100 calls to MountainArray.get will be judged Wrong Answer. Also, any solutions that attempt to circumvent the judge will result in disqualification.
# 
#  
# Example 1:
# 
# Input: mountainArr = [1,2,3,4,5,3,1], target = 3
# Output: 2
# Explanation: 3 exists in the array, at index=2 and index=5. Return the minimum index, which is 2.
# 
# Example 2:
# 
# Input: mountainArr = [0,1,2,4,2,1], target = 3
# Output: -1
# Explanation: 3 does not exist in the array, so we return -1.
# 
# 
#  
# Constraints:
# 
# 
# 	3 <= mountainArr.length() <= 10⁴
# 	0 <= target <= 10⁹
# 	0 <= mountainArr.get(index) <= 10⁹
# 
 

# """
# This is MountainArray's API interface.
# You should not implement it, or speculate about its implementation
# """
#class MountainArray:
#    def get(self, index: int) -> int:
#    def length(self) -> int:

class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        n = mountainArr.length()

        l, r = 1, n - 2
        while l < r:
            mid = (l + r) // 2
            if mountainArr.get(mid) < mountainArr.get(mid + 1):
                l = mid + 1
            else:
                r = mid
        peak = l

        def binary_search(l, r, ascending):
            while l <= r:
                mid = (l + r) // 2
                val = mountainArr.get(mid)
                if val == target:
                    return mid
                if (val < target) == ascending:
                    l = mid + 1
                else:
                    r = mid - 1
            return -1

        left = binary_search(0, peak, True)
        if left != -1:
            return left
        return binary_search(peak + 1, n - 1, False)

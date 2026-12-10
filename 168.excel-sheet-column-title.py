# Category: algorithms
# Level: Easy
# Percent: 48.026333%



# Given an integer columnNumber, return its corresponding column title as it appears in an Excel sheet.
# 
# For example:
# 
# A -> 1
# B -> 2
# C -> 3
# ...
# Z -> 26
# AA -> 27
# AB -> 28 
# ...
# 
# 
#  
# Example 1:
# 
# Input: columnNumber = 1
# Output: "A"
# 
# 
# Example 2:
# 
# Input: columnNumber = 28
# Output: "AB"
# 
# 
# Example 3:
# 
# Input: columnNumber = 701
# Output: "ZY"
# 
# 
#  
# Constraints:
# 
# 
# 	1 <= columnNumber <= 2³¹ - 1
# 
 
import string


class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        digits = string.ascii_uppercase
        n = columnNumber
        m = len(digits)

        res = ""
        while n > 0:
            n -= 1
            res = digits[n % m] + res
            n //= m
        return res

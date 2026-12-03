# Category: algorithms
# Level: Easy
# Percent: 54.024048%



# For two strings s and t, we say "t divides s" if and only if s = t + t + t + ... + t + t (i.e., t is concatenated with itself one or more times).
# 
# Given two strings str1 and str2, return the largest string x such that x divides both str1 and str2.
# 
#  
# Example 1:
# 
# 
# Input: str1 = "ABCABC", str2 = "ABC"
# 
# Output: "ABC"
# 
# 
# Example 2:
# 
# 
# Input: str1 = "ABABAB", str2 = "ABAB"
# 
# Output: "AB"
# 
# 
# Example 3:
# 
# 
# Input: str1 = "LEET", str2 = "CODE"
# 
# Output: ""
# 
# 
# Example 4:
# 
# 
# Input: str1 = "AAAAAB", str2 = "AAA"
# 
# Output: "" 
#
# 
#  
# Constraints:
# 
# 
# 	1 <= str1.length, str2.length <= 1000
# 	str1 and str2 consist of English uppercase letters.
# 
 

class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if len(str2) > len(str1):
            str1, str2 = str2, str1

        curr = ""
        ans = ""
        for i in range(len(str1)):
            curr += str1[i]

            if len(str1) % (i + 1) > 0 or len(str2) % (i + 1) > 0:
                continue
            
            s1_m, s2_m = len(str1) // (i + 1), len(str2) // (i + 1)
            if curr * s1_m == str1 and curr * s2_m == str2:
                ans = curr[:]
        return ans

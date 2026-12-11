# Category: algorithms
# Level: Easy
# Percent: 56.043602%



# In an alien language, surprisingly, they also use English lowercase letters, but possibly in a different order. The order of the alphabet is some permutation of lowercase letters.
# 
# Given a sequence of words written in the alien language, and the order of the alphabet, return true if and only if the given words are sorted lexicographically in this alien language.
# 
#  
# Example 1:
# 
# Input: words = ["hello","leetcode"], order = "hlabcdefgijkmnopqrstuvwxyz"
# Output: true
# Explanation: As 'h' comes before 'l' in this language, then the sequence is sorted.
# 
# 
# Example 2:
# 
# Input: words = ["word","world","row"], order = "worldabcefghijkmnpqstuvxyz"
# Output: false
# Explanation: As 'd' comes after 'l' in this language, then words[0] > words[1], hence the sequence is unsorted.
# 
# 
# Example 3:
# 
# Input: words = ["apple","app"], order = "abcdefghijklmnopqrstuvwxyz"
# Output: false
# Explanation: The first three characters "app" match, and the second string is shorter (in size.) According to lexicographical rules "apple" > "app", because 'l' > '∅', where '∅' is defined as the blank character which is less than any other character (More info).
# 
# 
#  
# Constraints:
# 
# 
# 	1 <= words.length <= 100
# 	1 <= words[i].length <= 20
# 	order.length == 26
# 	All characters in words[i] and order are English lowercase letters.
# 
 

class Solution:
    def isAlienSorted(self, words: list[str], order: str) -> bool:
        val = {}
        for i, c in enumerate(order):
            val[c] = i

        for i in range(1, len(words)):
            a, b = words[i - 1], words[i]
            eq = 0
            for j in range(min(len(a), len(b))):
                if a[j] == b[j]:
                    eq += 1
                    continue
                if val[a[j]] > val[b[j]]:
                    return False
                break
                
            if eq == min(len(a), len(b)) and len(a) > len(b):
                return False

        return True

# Category: algorithms
# Level: Medium
# Percent: 57.433838%



# You are given a 0-indexed string s and a dictionary of words dictionary. You have to break s into one or more non-overlapping substrings such that each substring is present in dictionary. There may be some extra characters in s which are not present in any of the substrings.
# 
# Return the minimum number of extra characters left over if you break up s optimally.
# 
#  
# Example 1:
# 
# Input: s = "leetscode", dictionary = ["leet","code","leetcode"]
# Output: 1
# Explanation: We can break s in two substrings: "leet" from index 0 to 3 and "code" from index 5 to 8. There is only 1 unused character (at index 4), so we return 1.
# 
# 
# 
# Example 2:
# 
# Input: s = "sayhelloworld", dictionary = ["hello","world"]
# Output: 3
# Explanation: We can break s in two substrings: "hello" from index 3 to 7 and "world" from index 8 to 12. The characters at indices 0, 1, 2 are not used in any substring and thus are considered as extra characters. Hence, we return 3.
# 
# 
#  
# Constraints:
# 
# 
# 	1 <= s.length <= 50
# 	1 <= dictionary.length <= 50
# 	1 <= dictionary[i].length <= 50
# 	dictionary[i] and s consists of only lowercase English letters
# 	dictionary contains distinct words
# 
 

from collections import defaultdict


class TrieNode:
    def __init__(self) -> None:
        self.children = defaultdict(TrieNode)
        self.end = False


class Trie:
    def __init__(self, words):
        self.root = TrieNode()
        for word in words:
            self.insert(word)

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children[ch]
        node.end = True


class Solution:
    def minExtraChar(self, s: str, dictionary: list[str]) -> int:
        trie = Trie(dictionary)
        n = len(s)
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            dp[i] = 1 + dp[i + 1]
            node = trie.root
            for j in range(i, n):
                if s[j] not in node.children:
                    break
                node = node.children[s[j]]
                if node.end:
                    dp[i] = min(dp[i], dp[j + 1])

        return dp[0]

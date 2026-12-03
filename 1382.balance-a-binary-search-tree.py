# Category: algorithms
# Level: Medium
# Percent: 86.29411%



# Given the root of a binary search tree, return a balanced binary search tree with the same node values. If there is more than one answer, return any of them.
# 
# A binary search tree is balanced if the depth of the two subtrees of every node never differs by more than 1.
# 
#  
# Example 1:
# 
# Input: root = [1,null,2,null,3,null,4,null,null]
# Output: [2,1,3,null,null,null,4]
# Explanation: This is not the only correct answer, [3,1,4,null,2] is also correct.
# 
# 
# Example 2:
# 
# Input: root = [2,1,3]
# Output: [2,1,3]
# 
# 
#  
# Constraints:
# 
# 
# 	The number of nodes in the tree is in the range [1, 10⁴].
# 	1 <= Node.val <= 10⁵
# 
 

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def balanceBST(self, root: TreeNode | None) -> TreeNode | None:
        inorder = []

        def dfs(node):
            if not node:
                return
            dfs(node.left)
            inorder.append(node.val)
            dfs(node.right)

        def construct(l, r):
            if l > r:
                return
            
            mid = l + (r - l) // 2
            ln = construct(l, mid - 1)
            rn = construct(mid + 1, r)

            node = TreeNode(inorder[mid], ln, rn)
            return node
        
        dfs(root)
        return construct(0, len(inorder) - 1)

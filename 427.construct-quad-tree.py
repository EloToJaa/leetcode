# Category: algorithms
# Level: Medium
# Percent: 78.84092%



# Given a n * n matrix grid of 0's and 1's only. We want to represent grid with a Quad-Tree.
# 
# Return the root of the Quad-Tree representing grid.
# 
# A Quad-Tree is a tree data structure in which each internal node has exactly four children. Besides, each node has two attributes:
# 
# 
# 	val: True if the node represents a grid of 1's or False if the node represents a grid of 0's. Notice that you can assign the val to True or False when isLeaf is False, and both are accepted in the answer.
# 	isLeaf: True if the node is a leaf node on the tree or False if the node has four children.
# 
# 
# class Node {
#     public boolean val;
#     public boolean isLeaf;
#     public Node topLeft;
#     public Node topRight;
#     public Node bottomLeft;
#     public Node bottomRight;
# }
# 
# We can construct a Quad-Tree from a two-dimensional area using the following steps:
# 
# 
# 	If the current grid has the same value (i.e all 1's or all 0's) set isLeaf True and set val to the value of the grid and set the four children to Null and stop.
# 	If the current grid has different values, set isLeaf to False and set val to any value and divide the current grid into four sub-grids as shown in the photo.
# 	Recurse for each of the children with the proper sub-grid.
# 
# 
# If you want to know more about the Quad-Tree, you can refer to the wiki.
# 
# Quad-Tree format:
# 
# You don't need to read this section for solving the problem. This is only if you want to understand the output format here. The output represents the serialized format of a Quad-Tree using level order traversal, where null signifies a path terminator where no node exists below.
# 
# It is very similar to the serialization of the binary tree. The only difference is that the node is represented as a list [isLeaf, val].
# 
# If the value of isLeaf or val is True we represent it as 1 in the list [isLeaf, val] and if the value of isLeaf or val is False we represent it as 0.
# 
#  
# Example 1:
# 
# Input: grid = [[0,1],[1,0]]
# Output: [[0,1],[1,0],[1,1],[1,1],[1,0]]
# Explanation: The explanation of this example is shown below:
# Notice that 0 represents False and 1 represents True in the photo representing the Quad-Tree.
# 
# 
# 
# Example 2:
# 
# 
# 
# Input: grid = [[1,1,1,1,0,0,0,0],[1,1,1,1,0,0,0,0],[1,1,1,1,1,1,1,1],[1,1,1,1,1,1,1,1],[1,1,1,1,0,0,0,0],[1,1,1,1,0,0,0,0],[1,1,1,1,0,0,0,0],[1,1,1,1,0,0,0,0]]
# Output: [[0,1],[1,1],[0,1],[1,1],[1,0],null,null,null,null,[1,0],[1,0],[1,1],[1,1]]
# Explanation: All values in the grid are not the same. We divide the grid into four sub-grids.
# The topLeft, bottomLeft and bottomRight each has the same value.
# The topRight have different values so we divide it into 4 sub-grids where each has the same value.
# Explanation is shown in the photo below:
# 
# 
# 
#  
# Constraints:
# 
# 
# 	n == grid.length == grid[i].length
# 	n == 2x where 0 <= x <= 6
# 
 

"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val, isLeaf, topLeft, topRight, bottomLeft, bottomRight):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        p = self.prefix
        return (
            p[row2 + 1][col2 + 1]
            - p[row1][col2 + 1]
            - p[row2 + 1][col1]
            + p[row1][col1]
        )

    def construct(self, grid: list[list[int]]) -> Node:
        R, C = len(grid), len(grid[0])
        self.prefix = [[0] * (C + 1) for _ in range(R + 1)]
        for i in range(R):
            for j in range(C):
                self.prefix[i + 1][j + 1] = (
                    grid[i][j]
                    + self.prefix[i][j + 1]
                    + self.prefix[i + 1][j]
                    - self.prefix[i][j]
                )

        
        root = Node(False, False, None, None, None, None)

        def dfs(node, row1, col1, row2, col2):
            reg_sum = self.sumRegion(row1, col1, row2, col2)
            if reg_sum == 0:
                node.val = False
                node.isLeaf = True
                return
            if reg_sum == (row2 - row1 + 1) * (col2 - col1 + 1):
                node.val = True
                node.isLeaf = True
                return

            mid_r = (row1 + row2) // 2
            mid_c = (col1 + col2) // 2

            node.isLeaf = False

            node.topLeft = Node(False, False, None, None, None, None)
            dfs(node.topLeft, row1, col1, mid_r, mid_c)

            node.topRight = Node(False, False, None, None, None, None)
            dfs(node.topRight, row1, mid_c + 1, mid_r, col2)

            node.bottomLeft = Node(False, False, None, None, None, None)
            dfs(node.bottomLeft, mid_r + 1, col1, row2, mid_c)

            node.bottomRight = Node(False, False, None, None, None, None)
            dfs(node.bottomRight, mid_r + 1, mid_c + 1, row2, col2)

        dfs(root, 0, 0, R - 1, C - 1)
        return root

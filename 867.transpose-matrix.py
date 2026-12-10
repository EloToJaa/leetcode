# Category: algorithms
# Level: Easy
# Percent: 76.698296%



# Given a 2D integer array matrix, return the transpose of matrix.
# 
# The transpose of a matrix is the matrix flipped over its main diagonal, switching the matrix's row and column indices.
# 
# 
# 
#  
# Example 1:
# 
# Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
# Output: [[1,4,7],[2,5,8],[3,6,9]]
# 
# 
# Example 2:
# 
# Input: matrix = [[1,2,3],[4,5,6]]
# Output: [[1,4],[2,5],[3,6]]
# 
# 
#  
# Constraints:
# 
# 
# 	m == matrix.length
# 	n == matrix[i].length
# 	1 <= m, n <= 1000
# 	1 <= m * n <= 10⁵
# 	-10⁹ <= matrix[i][j] <= 10⁹
# 
 

class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        res = []
        R, C = len(matrix), len(matrix[0])
        for c in range(C):
            res.append([])
            for r in range(R):
                res[-1].append(matrix[r][c])
        return res

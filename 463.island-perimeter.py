# Category: algorithms
# Level: Easy
# Percent: 74.47713%



# You are given row x col grid representing a map where grid[i][j] = 1 represents land and grid[i][j] = 0 represents water.
# 
# Grid cells are connected horizontally/vertically (not diagonally). The grid is completely surrounded by water, and there is exactly one island (i.e., one or more connected land cells).
# 
# The island doesn't have "lakes", meaning the water inside isn't connected to the water around the island. One cell is a square with side length 1. The grid is rectangular, width and height don't exceed 100. Determine the perimeter of the island.
# 
#  
# Example 1:
# 
# Input: grid = [[0,1,0,0],[1,1,1,0],[0,1,0,0],[1,1,0,0]]
# Output: 16
# Explanation: The perimeter is the 16 yellow stripes in the image above.
# 
# 
# Example 2:
# 
# Input: grid = [[1]]
# Output: 4
# 
# 
# Example 3:
# 
# Input: grid = [[1,0]]
# Output: 4
# 
# 
#  
# Constraints:
# 
# 
# 	row == grid.length
# 	col == grid[i].length
# 	1 <= row, col <= 100
# 	grid[i][j] is 0 or 1.
# 	There is exactly one island in grid.
# 
 
from collections import deque


class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        queue = deque()
        vis = set()
        R, C = len(grid), len(grid[0])

        for r in range(R):
            for c in range(C):
                if grid[r][c] == 1:
                    queue.append((r, c))
                    vis.add((r, c))
                    break
            if queue:
                break
        
        ans = 0
        dirs = ((-1, 0), (1, 0), (0, -1), (0, 1))

        while queue:
            r, c = queue.pop_left()
            
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if not (0 <= nr < R and 0 <= nc < C):
                    ans += 1
                    continue
                if grid[nr][nc] == 0:
                    ans += 1
                    continue
                if (nr, nc) in vis:
                    continue
                vis.add((nr, nc))
                queue.append((nr, nc))

        return ans

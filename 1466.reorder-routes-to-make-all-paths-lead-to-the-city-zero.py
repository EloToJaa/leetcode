# Category: algorithms
# Level: Medium
# Percent: 65.964386%



# There are n cities numbered from 0 to n - 1 and n - 1 roads such that there is only one way to travel between two different cities (this network form a tree). Last year, The ministry of transport decided to orient the roads in one direction because they are too narrow.
# 
# Roads are represented by connections where connections[i] = [ai, bi] represents a road from city ai to city bi.
# 
# This year, there will be a big event in the capital (city 0), and many people want to travel to this city.
# 
# Your task consists of reorienting some roads such that each city can visit the city 0. Return the minimum number of edges changed.
# 
# It's guaranteed that each city can reach city 0 after reorder.
# 
#  
# Example 1:
# 
# Input: n = 6, connections = [[0,1],[1,3],[2,3],[4,0],[4,5]]
# Output: 3
# Explanation: Change the direction of edges show in red such that each node can reach the node 0 (capital).
# 
# 
# Example 2:
# 
# Input: n = 5, connections = [[1,0],[1,2],[3,2],[3,4]]
# Output: 2
# Explanation: Change the direction of edges show in red such that each node can reach the node 0 (capital).
# 
# 
# Example 3:
# 
# Input: n = 3, connections = [[1,0],[2,0]]
# Output: 0
# 
# 
#  
# Constraints:
# 
# 
# 	2 <= n <= 5 * 10⁴
# 	connections.length == n - 1
# 	connections[i].length == 2
# 	0 <= ai, bi <= n - 1
# 	ai != bi
# 
 
from collections import defaultdict, deque


class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        graph_dir = set()
        graph_undir = defaultdict(list)
        
        for u, v in connections:
            graph_dir.add((u, v))
            graph_undir[u].append(v)
            graph_undir[v].append(u)

        vis = set()
        vis.add(0)
        depth = [0] * n
        def dfs(u, d):
            depth[u] = d
            for v in graph_undir[u]:
                if v in vis:
                    continue
                vis.add(v)
                dfs(v, d + 1)
        dfs(0, 0)

        q = deque()
        vis = set()
        for u, edges in graph_undir.items():
            if len(edges) == 1:
                q.append(u)
                vis.add(u)

        res = 0
        while q:
            u = q.popleft()
            for v in graph_undir[u]:
                if depth[v] >= depth[u]:
                    continue
                if (u, v) not in graph_dir:
                    res += 1
                if v in vis:
                    continue
                vis.add(v)
                q.append(v)
        return res        

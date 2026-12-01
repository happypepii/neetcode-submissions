"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""


class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        self.visited = {}
        return self.dfs(node)

    def dfs(self, node):
        if not node:
            return None
        if node in self.visited:
            return self.visited[node]

        clone = Node(node.val)
        self.visited[node] = clone

        for n in node.neighbors:
            clone.neighbors.append(self.dfs(n))

        return clone

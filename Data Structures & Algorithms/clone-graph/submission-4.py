"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # if not node:
        #     return None
        # copy = Node(node.val, [])
        # if not node.neighbors:
        #     return copy
        oldToNew = {}
        def dfs(root: Optional['Node']) -> Optional['Node']:
            if not root:
                return None
            # print('oldToNew', oldToNew, root.val)
            if root.val in oldToNew:
                # print('root.val: ' + str(root.val) + ' in oldToNew, return')
                return oldToNew[root.val]
            copy = Node(root.val, [])
            oldToNew[root.val] = copy
            if not root.neighbors:
                return copy
            for nei in root.neighbors:
                copyNei = dfs(nei)
                copy.neighbors.append(copyNei)
            return copy
        return dfs(node)
        
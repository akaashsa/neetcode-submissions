"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        if not node :
            return
        visited = {}
      
        


        def copy(node,visited):
            if node in visited:#{1,2,3}
                return visited[node]
            copyNode = Node(node.val)#2 3
            visited[node] = copyNode #{1,2,3}
            for v in node.neighbors:

                copyNeigbor = copy(v,visited) #2
                copyNode.neighbors.append(copyNeigbor) #3->2 2->3 and 2->1 and 1->2
            
            return copyNode

        return copy(node,visited)

        
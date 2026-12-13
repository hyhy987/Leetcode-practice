from collections import deque
"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        hashMap = {} 

        def clone(node):
            if not node:
                return
            else:
                newNode = Node(node.val, None)
                hashMap[node] = newNode
                for neighbor in node.neighbors:
                    if neighbor in hashMap:
                        newNode.neighbors.append(hashMap[neighbor])
                    else:
                        hashMap[neighbor] = clone(neighbor)
                        newNode.neighbors.append(hashMap[neighbor])
                return newNode

        return clone(node)        
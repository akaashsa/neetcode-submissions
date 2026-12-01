# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        path_p = []
        path_q = []

        curr = root
        while curr:
            path_p.append(curr)
            if curr.val == p.val:
                break
            elif p.val < curr.val:
                curr = curr.left
            else:
                curr = curr.right

        curr = root
        while curr:
            path_q.append(curr)
            if curr.val == q.val:
                break
            elif q.val < curr.val:
                curr = curr.left
            else:
                curr = curr.right

        lca = root

        for node_p, node_q in zip(path_p, path_q):
            if node_p != node_q:
                break
            lca = node_p

        return lca
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        

        if not root:
            return []
        ans = [[root.val]]

        q = deque()
        q.append(root)
        curr = []

        while q:
            node =  q.popleft()
            if node.left:
                curr.append(node.left)
            
            if node.right:
                curr.append(node.right)
            
            if not q:
                val = []
                
                while curr:
                    popped = curr.pop(0)
                    val.append(popped.val)
                    q.append(popped)
                if val:
                    ans.append(val)
        

        return ans
            


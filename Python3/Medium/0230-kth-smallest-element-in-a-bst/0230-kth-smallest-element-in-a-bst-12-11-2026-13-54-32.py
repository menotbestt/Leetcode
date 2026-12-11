# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        cnt = 0
        res = None
        def inorder(node):
            nonlocal cnt, res
            if not node:
                return 
            
            inorder(node.left)
            cnt += 1
            if cnt == k:
                res = node.val
                return 
                
            inorder(node.right)
        inorder(root)
        return res


        
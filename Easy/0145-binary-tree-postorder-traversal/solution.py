# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        def postorder(root,L):
            if root == None :
                return None
            postorder(root.left,L)
            postorder(root.right,L)
            L.append(root.val)
        L = []
        postorder(root,L)
        return L
        

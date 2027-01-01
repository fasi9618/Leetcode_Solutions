# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def depth(self,root):
        if root == None :
           return 0
        L = self.depth(root.left)
        R = self.depth(root.right)
        
        return 1+max(L,R)

    def isBalanced(self, root: TreeNode | None) -> bool:
        
        if root  == None :
            return True

        L = self.depth(root.left)
        R = self.depth(root.right)

        if abs(L-R) >  1 :
            return False

        return self.isBalanced(root.left) and self.isBalanced(root.right)



            
         

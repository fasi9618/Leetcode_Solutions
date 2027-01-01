# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        if root == None :
            return 0 
        s = 0    

        if root.left and root.left.right == None  and root.left.left == None:
           s += root.left.val

        L = self.sumOfLeftLeaves(root.left)
        R = self.sumOfLeftLeaves(root.right)
        
        return s+L+R

 
      
        

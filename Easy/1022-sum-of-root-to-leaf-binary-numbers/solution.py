# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def sumRootToLeaf(self, root):
        L = []
        def solve(root,num):
            if root == None:
                return 0
            num =  num * 2 + root.val
        
            if root.left == None and root.right == None:
                return num

            L = solve(root.left,num)
            R = solve(root.right,num)
            return L + R

        return solve(root,0)

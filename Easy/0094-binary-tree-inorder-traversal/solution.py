# Definition for a binary tree node.
# class TreeNode(object):
#     def _init_(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def inorder(self,root,L):
        if(root==None):
            return L #Base condition
        self.inorder(root.left,L)
        L.append(root.val)
        self.inorder(root.right,L)


    def inorderTraversal(self, root):
        L = []
        self.inorder(root,L)
        return L

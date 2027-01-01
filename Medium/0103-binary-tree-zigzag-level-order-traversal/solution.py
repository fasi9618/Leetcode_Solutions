# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def zigzagLevelOrder(self, root):
        A = []
        if root == None:
            return A
        
        flag = True

        Q = []
        Q.append(root)
        while(len(Q)>0):
            temp = []
            n = len(Q)
            for i in range(n):
                a = Q.pop(0)
                if(a.left):
                    Q.append(a.left)
                if(a.right):
                    Q.append(a.right)
                temp.append(a.val)
            if(flag):
                A.append(temp)
                flag=False
            else:
                A.append(temp[::-1])
                flag=True
        return A

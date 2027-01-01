
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        ans = []

        if root == None:
            return ans

        q = [root]

        while len(q) > 0:
            temp = []
            n = len(q)

            for i in range(n):
                a = q.pop(0)
                temp.append(a.val)

                if a.left != None:
                    q.append(a.left)

                if a.right != None:
                    q.append(a.right)

            ans.append(temp)

        return ans

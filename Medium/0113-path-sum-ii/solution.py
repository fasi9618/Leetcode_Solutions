class Solution(object):
    def pathSum(self, root, targetSum):
        res = []

        def check(root, l):
            if root == None:
                return res

            l.append(root.val)

            if root.left == None and root.right == None:
                if sum(l) == targetSum:
                    res.append(l.copy())

            check(root.left, l)
            check(root.right, l)

            l.pop()

        check(root, [])
        return res

class Solution:
    def inorder(self, root, l):
        if root == None:
            return l

        self.inorder(root.left, l)
        l.append(root.val)
        self.inorder(root.right, l)

        return l

    def isValidBST(self, root: TreeNode | None) -> bool:
        l = []

        self.inorder(root, l)

        n = len(l)

        for i in range(n - 1):
            if l[i] >= l[i + 1]:
                return False

        return True

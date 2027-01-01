class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        ans = []
        for i in range(len(matrix)):
            s = 0
            for j in range(len(matrix[i])):
                s += matrix[i][j]
            ans.append(s)
        return ans   


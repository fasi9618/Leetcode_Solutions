class Solution:
    def canAliceWin(self, n: int) -> bool:
        ct = 10

        while n >= ct:
            n -= ct
            ct -= 1

        return ct % 2 == 1

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        s1 = set()
        s1.update(nums)

        if len(nums) == len(s1) :
            return False
        return True

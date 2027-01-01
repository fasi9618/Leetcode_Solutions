class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        d = {}
        st2 = []

        for i in nums2:
            while st2 and st2[-1] < i:
                val = st2.pop()
                d[val] = i

            st2.append(i)

        ans = []
        for i in nums1:
            if i in d:
                ans.append(d[i])
            else:
                ans.append(-1)

        return ans
    


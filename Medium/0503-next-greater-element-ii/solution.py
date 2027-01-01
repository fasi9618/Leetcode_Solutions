class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        n = len(nums)
        st = []
        d = {}

        for i in range(2*n-1, -1, -1):
            val = nums[i % n]

            while st and st[-1] <= val:
                st.pop()

            if i < n:
                if st:
                    d[i] = st[-1] 
                else:
                    d[i] = -1

            st.append(val)

        return [d[i] for i in range(n)]

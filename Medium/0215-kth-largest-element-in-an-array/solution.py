class Solution :
    def findKthLargest(self, nums: list[int], k: int) -> int:
        for i in range(len(nums)):
            nums[i] = -nums[i]

        heapq.heapify(nums)

        for i in range(k):
            val = heapq.heappop(nums)

        return -val
        

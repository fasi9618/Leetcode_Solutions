class Solution(object):
    def numOfSubarrays(self, arr, k, threshold):
        s = 0
        ct = 0
        n = len(arr)
        for i in range(k):
            s += arr[i]
        if s / k >= threshold:
            ct += 1
        for i in range(k, n):
            s = s - arr[i - k] + arr[i]
            if s / k >= threshold:
                ct += 1
        return ct


class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        ct = {}
        for i in range(len(arr)) :
            if arr[i] not in ct :
               ct[arr[i]] = 1
            else:
                ct[arr[i]] += 1
        for i in range(len(arr)) :
            if ct[arr[i]] == 1 :
               k -= 1
               if k == 0 :
                  return arr[i]
        return ""

class Solution:
    def frequencySort(self, s: str) -> str:
        freq = {}
        ans = ""
        for char in s:
            freq[char] = freq.get(char, 0) + 1
        sd = sorted(freq.items(), key=lambda x: x[1], reverse=True)

        for i,j in sd :
            ans += i * j
        return ans    
                 



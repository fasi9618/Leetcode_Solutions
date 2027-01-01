class Solution:
    def validStrings(self, n: int) -> List[str]:
        res = []
        def generate(s : str):
            if len(s) == n:
                res.append(s)
                return
            generate(s +"1")

            if s == "" or s[-1] != "0":
                generate(s+"0")
        generate("")
        return res
  
            

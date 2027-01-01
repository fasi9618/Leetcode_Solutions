class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        d = {}

        for u,v in paths:
            if u in d :
               d[u] += 1
            else:
              d[u] = 1
        for u,v in paths:
            if v not in d:
               d[v] = 0

        for u,v in d.items():
            if d[u] == 0:
               return u
        return None 


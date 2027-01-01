class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph = {}
        graph = {i:[] for i in range(numCourses)}
        for u,v in prerequisites :
            graph[v].append(u)

        d={u:0 for u in graph}
        #indegree
        for u in graph:
            for v in graph[u]:
                d[v]+=1 
        ans = []
        q=[]
        for i in d:
            if d[i]==0:
                q.append(i)
        ans=[]
        
        while q:
            data=q.pop(0) #0
            ans.append(data)  # [0]
            for i in graph[data]: #[2,4]
                d[i]-=1
                if d[i]==0:
                    q.append(i)
        if len(ans) == numCourses:
           return True
        else:
           return False   
        

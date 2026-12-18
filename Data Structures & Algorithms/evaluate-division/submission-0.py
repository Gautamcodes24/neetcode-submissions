class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        adj = defaultdict(list)
        for indx , val in enumerate(equations):
            adj[val[0]].append((val[1],values[indx]))
            adj[val[1]].append((val[0],1/values[indx]))
        
        def bfs(src , des):
            if src not in adj or des not in adj:
                return -1
            q , visit = deque([(src,1)]) , set()
            visit.add(src)
            while q:
                node , w = q.popleft()
                if node == des:
                    return w
                for nei , weight in adj[node]:
                    if nei not in visit:
                        q.append((nei,w * weight))
                        visit.add(nei)
            return -1
        
        #running query 
        return [bfs(nom , demoni) for nom , demoni in queries]
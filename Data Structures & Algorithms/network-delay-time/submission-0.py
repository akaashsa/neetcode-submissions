class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        # make adjacency list
        # declare a min heap (with starting 0, src)
        # declare a visited set(to  check connected graph)
        # go through min heap one by one
        # for each element that we go through check if its visited its adjacency list  and for each member check if we have it in min heap AND its not visited, if its there continue else add the minimal distance
        # pop out the mtop element and keep filling rest of it
        # at each point maintain the largest signal time
        # 
        adj = defaultdict(list)
        for i,j,w in times:
                adj[i].append((j,w))
        

        shortest =[(0,k)]
        visited = set()
        max_time = 0
        while shortest:
            w1,n1 = heapq.heappop(shortest)

            if n1 in visited:
                continue
            
            visited.add(n1)
            
            max_time = max(max_time,w1)
            for v,w2 in adj[n1]:
                if  v not in visited :
                    heapq.heappush(shortest,(w1+w2,v))

            


        return max_time if len(visited) == n else -1


        
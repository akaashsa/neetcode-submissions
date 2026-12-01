class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {ch: set() for word in words for ch in word}

        for j,k in zip(words,words[1:]):
            min_len = min(len(j),len(k))
            if len(k) < len(j)and j[:min_len] == k[:min_len]:
                return ""
            
            else:
                for z in range(len(j)):
                    if j[z]!=k[z]:
                        adj[j[z]].add(k[z])
                        break


        visited = {}
        result = []

        def dfs(ch):
            # True means this character is currently in the DFS path:
            # therefore, we found a cycle.
            if ch in visited:
                return visited[ch]

            visited[ch] = True

            for neighbor in adj[ch]:
                if dfs(neighbor):
                    return True

            # Mark as fully processed
            visited[ch] = False
            result.append(ch)
            return False

        # Visit every character, including disconnected characters
        for ch in adj:
            if dfs(ch):
                return ""

        # reverse() changes the list in place and returns None
        result.reverse()
        return "".join(result)

        
    

        
class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        chars = set("".join(words))
        indegree = {ch:0 for ch in chars}
        adj = {ch: set() for ch in chars}

        n = len(chars)
        for i in range(1, len(words)):
            w1 = words[i-1]
            w2 = words[i]

            j = 0

            while j < len(w1) and j < len(w2):
                if w1[j] != w2[j]:
                    u = w1[j]
                    v = w2[j]
                    
                    if v not in adj[u]:
                        adj[u].add(v)
                        indegree[v] += 1
                    break
                j += 1
            
            if j == len(w2) and len(w1) > len(w2):
                return ""

        q = deque()
        ans = ""
        for ch in chars:
            if indegree[ch] == 0:
                q.append(ch)
        
        while q:
            node = q.popleft()
            ans += node
            for nei in adj[node]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)
        
        if len(ans) != n:
            return ""
        
        return ans
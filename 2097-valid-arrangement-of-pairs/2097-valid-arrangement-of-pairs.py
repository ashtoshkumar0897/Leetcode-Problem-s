class Solution:
    def validArrangement(self, pairs):
        from collections import defaultdict

        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1

        start = pairs[0][0]

        for node in graph:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break

        ans = []

        def dfs(node):
            while graph[node]:
                nxt = graph[node].pop()
                dfs(nxt)

            ans.append(node)

        dfs(start)

        ans.reverse()

        result = []

        for i in range(len(ans) - 1):
            result.append([ans[i], ans[i + 1]])

        return result
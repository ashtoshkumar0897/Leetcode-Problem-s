class Solution:
    def validArrangement(self, pairs):
        adj = defaultdict(list)
        deg = defaultdict(int)

        # Build graph
        for start, end in pairs:
            adj[start].append(end)
            deg[start] += 1
            deg[end] -= 1

        # Find starting node
        start = next(iter(deg))

        for node, d in deg.items():
            if d == 1:
                start = node
                break

        # Iterative Hierholzer's Algorithm
        stack = [start]
        rpath = []

        while stack:
            node = stack[-1]

            if not adj[node]:
                rpath.append(node)
                stack.pop()
            else:
                nxt = adj[node].pop()
                stack.append(nxt)

        # Build answer
        ans = []

        for i in range(len(rpath) - 2, -1, -1):
            ans.append([rpath[i + 1], rpath[i]])

        return ans
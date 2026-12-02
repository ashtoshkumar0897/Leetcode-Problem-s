
class Solution:
    def __init__(self):
        self.parent = []
        self.rank = []

    def find(self, x):
        if x == self.parent[x]:
            return x

        self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        x_parent = self.find(x)
        y_parent = self.find(y)

        if x_parent == y_parent:
            return

        if self.rank[x_parent] > self.rank[y_parent]:
            self.parent[y_parent] = x_parent

        elif self.rank[x_parent] < self.rank[y_parent]:
            self.parent[x_parent] = y_parent

        else:
            self.parent[x_parent] = y_parent
            self.rank[y_parent] += 1

    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)

        # Initialize DSU
        self.parent = list(range(n))
        self.rank = [0] * n

        # Union all pairs
        for x, y in pairs:
            self.union(x, y)

        # Group indices by root
        mp = {}

        for i in range(n):
            root = self.find(i)
            if root not in mp:
                mp[root] = []
            mp[root].append(i)

        # Sort characters within each group
        s = list(s)

        for indices in mp.values():
            chars = sorted(s[idx] for idx in indices)

            for k, idx in enumerate(indices):
                s[idx] = chars[k]

        return ''.join(s)
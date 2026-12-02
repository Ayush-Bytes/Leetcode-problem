from collections import defaultdict


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        for a, b in pairs:
            union(a, b)

        groups = defaultdict(list)
        for idx in range(n):
            groups[find(idx)].append(idx)

        res = list(s)
        for indices in groups.values():
            # indices पहले से ascending order में हैं क्योंकि idx 0..n-1 से iterate किया गया है
            chars = sorted(res[i] for i in indices)
            for i, ch in zip(indices, chars):
                res[i] = ch

        return "".join(res)
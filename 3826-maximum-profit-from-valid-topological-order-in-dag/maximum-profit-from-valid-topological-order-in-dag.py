from typing import List

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= (1 << u)

        size = 1 << n
        NEG_INF = -10**18
        dp = [NEG_INF] * size
        dp[0] = 0

        for mask in range(size):
            cur = dp[mask]
            if cur == NEG_INF:
                continue
            pos = mask.bit_count() + 1
            for u in range(n):
                bit = 1 << u
                if not (mask & bit) and (mask & prereq[u]) == prereq[u]:
                    nxt = mask | bit
                    cand = cur + score[u] * pos
                    if cand > dp[nxt]:
                        dp[nxt] = cand

        return dp[size - 1]
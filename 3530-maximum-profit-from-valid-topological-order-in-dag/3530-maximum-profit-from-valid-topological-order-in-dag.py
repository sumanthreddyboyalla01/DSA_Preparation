class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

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
                if not (mask & bit) and (prereq[u] & mask) == prereq[u]:
                    nmask = mask | bit
                    val = cur + score[u] * pos
                    if val > dp[nmask]:
                        dp[nmask] = val

        return dp[size - 1]
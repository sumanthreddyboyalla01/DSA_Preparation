from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        pref_nums = [0] * n
        cur = 0
        for i in range(n):
            cur += nums[i]
            pref_nums[i] = cur

        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        total_cost = pref_cost[n]

        # dp[i] = min cost to divide nums[i:] when nums[i:] is treated as starting at index 1
        dp = [0] * (n + 1)
        INF = 10**30

        for i in range(n - 1, -1, -1):
            best = INF
            base_cost = pref_cost[i]
            for j in range(i, n):
                seg_cost = pref_cost[j + 1] - base_cost
                suffix_cost_after_j = total_cost - pref_cost[j + 1]
                val = (
                    (pref_nums[j] + k) * seg_cost
                    + dp[j + 1]
                    + k * suffix_cost_after_j
                )
                if val < best:
                    best = val
            dp[i] = best

        return dp[0]
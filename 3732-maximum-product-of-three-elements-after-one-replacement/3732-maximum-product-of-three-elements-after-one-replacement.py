from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        C = 10**5

        # Top 3 largest and bottom 2 smallest values in nums
        nums_sorted = sorted(nums)
        max1, max2, max3 = nums_sorted[-1], nums_sorted[-2], nums_sorted[-3]
        min1, min2 = nums_sorted[0], nums_sorted[1]

        # Top 2 largest absolute values in nums
        abs_sorted = sorted((abs(x) for x in nums), reverse=True)
        abs1, abs2 = abs_sorted[0], abs_sorted[1]

        return max(
            C * abs1 * abs2,
            max1 * max2 * max3,
            min1 * min2 * max1,
        )
from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left_end[i]: length of arithmetic subarray ending at i with diff nums[i] - nums[i-1]
        left_end = [1] * n
        # right_start[i]: length of arithmetic subarray starting at i with diff nums[i+1] - nums[i]
        right_start = [1] * n

        ans = 2

        for i in range(1, n):
            if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left_end[i] = left_end[i - 1] + 1
            else:
                left_end[i] = 2
            ans = max(ans, left_end[i])

        for i in range(n - 2, -1, -1):
            if i + 2 < n and nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right_start[i] = right_start[i + 1] + 1
            else:
                right_start[i] = 2
            ans = max(ans, right_start[i])

        # Try replacing nums[i] for every index i
        for i in range(n):
            # Case 2: Extend left segment ending at i - 1 by replacing nums[i]
            if i - 1 >= 0:
                ans = max(ans, left_end[i - 1] + 1)

            # Case 3: Extend right segment starting at i + 1 by replacing nums[i]
            if i + 1 < n:
                ans = max(ans, right_start[i + 1] + 1)

            # Case 1: Bridge i - 1 and i + 1 by replacing nums[i]
            if 0 < i < n - 1:
                diff2 = nums[i + 1] - nums[i - 1]
                if diff2 % 2 == 0:
                    d = diff2 // 2

                    # Left part ending at i - 1 with common difference d
                    if i - 2 >= 0 and nums[i - 1] - nums[i - 2] == d:
                        l_len = left_end[i - 1]
                    else:
                        l_len = 1

                    # Right part starting at i + 1 with common difference d
                    if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                        r_len = right_start[i + 1]
                    else:
                        r_len = 1

                    ans = max(ans, l_len + 1 + r_len)

        return ans
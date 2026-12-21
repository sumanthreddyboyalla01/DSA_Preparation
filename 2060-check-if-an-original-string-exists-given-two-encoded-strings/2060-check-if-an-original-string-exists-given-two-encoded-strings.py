from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def parse_lengths(s: str, start: int) -> list[int]:
            vals = []
            num = 0
            idx = start
            while idx < len(s) and s[idx].isdigit():
                num = num * 10 + int(s[idx])
                vals.append((num, idx + 1))
                idx += 1
            return vals

        @lru_cache(None)
        def dp(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            # Expand digit runs on s1
            if i < n1 and s1[i].isdigit():
                for val, nxt_i in parse_lengths(s1, i):
                    if dp(nxt_i, j, diff + val):
                        return True

            # Expand digit runs on s2
            if j < n2 and s2[j].isdigit():
                for val, nxt_j in parse_lengths(s2, j):
                    if dp(i, nxt_j, diff - val):
                        return True

            # Exact letter match when balanced
            if diff == 0 and i < n1 and j < n2 and s1[i] == s2[j]:
                if dp(i + 1, j + 1, 0):
                    return True

            # s1 is ahead by `diff` wildcards -> consume a letter from s2
            if diff > 0 and j < n2 and s2[j].isalpha():
                if dp(i, j + 1, diff - 1):
                    return True

            # s2 is ahead by `-diff` wildcards -> consume a letter from s1
            if diff < 0 and i < n1 and s1[i].isalpha():
                if dp(i + 1, j, diff + 1):
                    return True

            return False

        return dp(0, 0, 0)
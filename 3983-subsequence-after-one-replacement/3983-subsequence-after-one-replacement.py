class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        left_end = [-1] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            left_end[i] = j
            j += 1

        if left_end[-1] != -1:
            return True

        right_start = [m] * n
        k = m - 1
        for i in range(n - 1, -1, -1):
            while k >= 0 and t[k] != s[i]:
                k -= 1
            if k < 0:
                break
            right_start[i] = k
            k -= 1

        for i in range(n):
            prev_idx = left_end[i - 1] if i > 0 else -1
            next_idx = right_start[i + 1] if i + 1 < n else m
            if (i == 0 or prev_idx != -1) and (i == n - 1 or next_idx != m):
                if prev_idx + 2 <= next_idx:
                    return True

        return False
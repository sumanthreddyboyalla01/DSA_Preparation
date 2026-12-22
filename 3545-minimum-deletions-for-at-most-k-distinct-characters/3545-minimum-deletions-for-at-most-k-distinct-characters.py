from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted(Counter(s).values())
        extra = len(freq) - k
        if extra <= 0:
            return 0
        return sum(freq[:extra])
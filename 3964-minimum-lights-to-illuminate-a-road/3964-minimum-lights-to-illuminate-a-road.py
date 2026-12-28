class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1

        ans = 0
        cover = 0
        bulb_right = -1
        for i in range(n):
            cover += diff[i]
            if cover == 0 and i > bulb_right:
                ans += 1
                j = min(n - 1, i + 1)
                bulb_right = min(n - 1, j + 1)
        return ans
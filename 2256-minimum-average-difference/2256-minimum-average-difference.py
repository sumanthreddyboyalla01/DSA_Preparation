class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        left_sum = 0
        
        min_diff = float('inf')
        best_index = 0
        
        for i in range(n):
            left_sum += nums[i]
            right_sum = total_sum - left_sum
            
            left_count = i + 1
            right_count = n - i - 1
            
            left_avg = left_sum // left_count
            right_avg = right_sum // right_count if right_count > 0 else 0
            
            diff = abs(left_avg - right_avg)
            
            # Strict '<' keeps the smaller index on ties
            if diff < min_diff:
                min_diff = diff
                best_index = i
                if min_diff == 0:
                    break
                    
        return best_index
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        else:
            best_sum = nums[0]
            current_sum = nums[0]
            for n in nums[1:]:
                current_sum = max(current_sum + n, n)
                best_sum = max(best_sum, current_sum)
        return best_sum
    
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 0:
            return [[]]
        elif len(nums) == 1:
            return [[], [nums[0]]]
        else:
            power_set = []
            for i in self.subsets(nums[1:]):
                power_set.append([nums[0]] + i)
                power_set.append(i)
            return power_set


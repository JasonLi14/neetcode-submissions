class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        possible = {}
        for i in range(len(nums)):
            possible[target-nums[i]] = i
        all_possibles = possible.keys()
        for i in range(len(nums)):
            if nums[i] in all_possibles:
                if i < possible[nums[i]]:
                    return [i, possible[nums[i]]]
                elif i > possible[nums[i]]:
                    return [possible[nums[i]], i]
        return [0, 1]
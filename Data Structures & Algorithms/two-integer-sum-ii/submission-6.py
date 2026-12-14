class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0
        j = len(numbers) - 1
        the_sum = numbers[i] + numbers[j]
        while the_sum != target:
            # print(the_sum, i, j)
            if the_sum < target:
                i += 1
            elif the_sum > target:
                j -= 1
            the_sum = numbers[i] + numbers[j]
        return [i + 1, j + 1]
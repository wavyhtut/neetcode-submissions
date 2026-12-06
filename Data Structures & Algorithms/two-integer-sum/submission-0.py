class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for index, n in enumerate(nums):
            if (target - n) in seen:
                return [seen.get(target - n, 0), index]
            seen[n] = index
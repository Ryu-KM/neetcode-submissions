class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        storage = {}

        for i, val in enumerate(nums):
            half_of_target = target - val
            if half_of_target in storage:
                return [storage[half_of_target], i]
            storage[val] = i

        
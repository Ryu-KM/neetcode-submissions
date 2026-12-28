class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Hashmap

        my_map = {}

        # grab index and value from nums
        for i,num in enumerate(nums):
            complement = target - num

            if complement in my_map:
                return [my_map[complement],i]

            my_map[num] = i
        
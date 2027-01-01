class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # looking in the array for two indcies -> hashmap

        store = {}

        for i,val in enumerate(nums):
            other_half = target - val
            if other_half in store:
                return [store[other_half], i]
            store[val] = i
        
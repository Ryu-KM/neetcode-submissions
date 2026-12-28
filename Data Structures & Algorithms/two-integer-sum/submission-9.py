class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #hashmap
        my_map = {}

        #loop through and grab index and val
        for i,val in enumerate(nums):
            comp = target - val
            # if the comp is found in the hashmap then return the index of the comp and the current value
            if comp in my_map:
                return [my_map[comp],i]
            #else output info to hashmap
            my_map[val] = i


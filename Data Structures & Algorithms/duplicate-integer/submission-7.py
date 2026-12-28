class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        #hashmap - looking for a number in the list twice

        #hash
        my_map = {}

        #loop through list
        for i,val in enumerate(nums):
            if val in my_map:
                return True
            my_map[val] = i
        return False

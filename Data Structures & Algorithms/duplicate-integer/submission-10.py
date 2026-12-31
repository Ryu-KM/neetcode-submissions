class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # specifically seaching for a value in an array and returning a bool value -> counting hashmap
        countNumbers = {}

        # loop through the entire array adding values to the hashmap
        for val in nums:
            countNumbers[val] = countNumbers.get(val,0) + 1
       
        # loop through the array again and check if any value has a count of 2 or greater
        for item in nums:
            if countNumbers.get(item, 0) > 1:
                return True
        return False
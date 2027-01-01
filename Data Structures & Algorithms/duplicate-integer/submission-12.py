class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # appears more than twice means counting -> counting hashmap

        # init hashmap - populate dict with frequency of numbers
        countN = {}

        for item in nums:
            countN[item] = countN.get(item, 0) + 1
        
        for n in nums:
            if countN.get(n,0) > 1:
                return True
        return False
        
        # O(2n) => O(n) time
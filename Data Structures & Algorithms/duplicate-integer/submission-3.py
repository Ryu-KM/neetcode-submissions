class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()

        # convert list to set
        my_set = set(nums)

        # convert set back to list
        my_new_list = sorted(list(my_set))

        # check if their any diffs
        if my_new_list == nums:
            return False
        else:
            return True
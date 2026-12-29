class Solution:
    def isPalindrome(self, s: str) -> bool:
        # define left and right
        l = 0
        r = len(s) - 1
        #while left is less than right
        while l < r:
            # loop through the left side to the right
            while l < r and not s[l].isalnum():
                l += 1
            # loop through the right side to the left
            while l < r and not s[r].isalnum(): 
                r -= 1
            # check if it is not equal
            if s[l].lower() != s[r].lower():
                return False
            # loop through
            l += 1
            r -= 1
        return True

        
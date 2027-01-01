class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        #validating that a string is the same  - using a pointer from opposite ends
        l = 0
        r = len(s) - 1

        while l < r:
            #while loop to loop through the string for both pointers
            while l < r and not s[l].isalnum():
                l += 1
            while l < r and not s[r].isalnum():
                r -= 1
            
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        return True

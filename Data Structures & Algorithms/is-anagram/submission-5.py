class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        #hashmap init
        countS = {}
        countT = {}

        # loop through string and grab all string and index data to store in hashmap
        for i in range(len(s)):
            countS[s[i]] = countS.get(s[i],0) + 1
            countT[t[i]] = countT.get(t[i],0) + 1
        # check if the count is the same
        for c in countS:
            if countS[c] != countT.get(c,0):
                return False

        return True
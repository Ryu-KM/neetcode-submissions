class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        # need to create a freq structure to idenitfy if the two inputs are anagrams
        countS = {}
        countT = {}

        for charS in s:
            countS[charS] = 1 + countS.get(charS,0)
        
        for charT in t:
            countT[charT] = 1 + countT.get(charT,0)
        
        # print(f"countS: {countS}")
        # print(f"countT: {countT}")


        # frequency table is populated need to determine if they align
        for item in countS:
            if countS[item] != countT.get(item,0):
                return False
        return True
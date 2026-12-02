class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        return sorted(s)==sorted(t)
        

    

        



''' 1. sort and check if equal
2. hashmap with frequency and check if equal
3. hashtable of size 26 and update freq, then check if equal'''
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        # return sorted(s) == sorted(t)

        freqS,freqT = {}, {}
        for i in range(len(s)):
            freqS[s[i]] = 1 + freqS.get(s[i],0)
            freqT[t[i]] = 1 + freqT.get(t[i],0)
        return freqS == freqT

       











''' 1. Sort: Sort and check for equality
2. Hashmap: add freq to hashmaps and check for equality
3. Hashtable: create list of size 26 and inc-dec the value and check if all zero '''

    

        
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        # return sorted(s)==sorted(t)

        mapS,mapT = {},{}
        for i in range(len(s)):
            mapS[s[i]] = 1 + mapS.get(s[i],0)
            mapT[t[i]] = 1 + mapT.get(t[i],0)
        return mapS == mapT

    

''' 1. sort and check if equal - O(nlogn+mlogn), O(m+n)
2. hashmap with frequency and check if equal - O(m+m+n+k), O(m+n)
3. hashtable of size 26 and update freq, then check if equal'''
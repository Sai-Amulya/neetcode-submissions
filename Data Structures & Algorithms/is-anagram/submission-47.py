class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        # return sorted(s)==sorted(t)

        # mapS,mapT = {},{}
        # for i in range(len(s)):
        #     mapS[s[i]] = 1 + mapS.get(s[i],0)
        #     mapT[t[i]] = 1 + mapT.get(t[i],0)
        # return mapS == mapT

        count = [0] * 26
        for i in range(len(s)):
            count[ord(s[i])-ord('a')] += 1
            count[ord(t[i])-ord('a')] -= 1
        for c in count:
            if c!=0:
                return False
        return True

    

''' 1. sort and check if equal - O(nlogn+mlogm), O(m+n+m+n)
2. hashmap with frequency and check if equal - O(m+m+n+k), O(26+26)
3. hashtable of size 26 and update freq, then check if equal - O(m+m+n+26), O(26)'''
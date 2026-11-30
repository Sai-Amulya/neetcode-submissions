class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        # return sorted(s) == sorted(t)

        # freqS,freqT = {}, {}
        # for i in range(len(s)):
        #     freqS[s[i]] = 1 + freqS.get(s[i],0)
        #     freqT[t[i]] = 1 + freqT.get(t[i],0)
        # return freqS == freqT

        count = [0] * 26
        for i in range(len(s)):
            count[ord(s[i])-ord('a')] += 1
            count[ord(t[i])-ord('a')] -= 1
        for n in count:
            if n != 0:
                return False
        return True

''' 1. Sort: Sort and check for equality- O(nlogn+mlogm+n+m), O(n+m)
2. Hashmap: add freq to hashmaps and check for equality- O(n+m+n), O(n+m)
3. Hashtable: create list of size 26 and inc-dec the value and check if all zero- O(n+m+n+26), O(26) '''

    

        
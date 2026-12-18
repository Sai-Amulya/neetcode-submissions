class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)
        for s in strs:
            hashtable = [0]*26
            for c in s:
                hashtable[ord(c)-ord('a')] += 1
            hashmap[tuple(hashtable)].append(s)
        return list(hashmap.values())
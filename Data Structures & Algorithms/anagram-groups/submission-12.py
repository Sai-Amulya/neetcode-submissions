# Hashtable: use the hashtable array to tuple as key and append to values
# 
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)
        for s in strs:
            table = [0] * 26
            for c in s:
                table[ord(c)-ord('a')] += 1
            hashmap[tuple(table)].append(s)
        return list(hashmap.values())


        
        
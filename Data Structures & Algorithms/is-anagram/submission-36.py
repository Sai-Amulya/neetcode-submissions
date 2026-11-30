class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)
       











''' 1. Sort: Sort and check for equality
2. Hashmap: add freq to hashmaps and check for equality
3. Hashtable: create list of size 26 and inc-dec the value and check if all zero '''

    

        
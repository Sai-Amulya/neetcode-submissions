# Sort and check for equality
# O(nlogn+mlogm), O(n+m)
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        return sorted(s) == sorted(t)
        
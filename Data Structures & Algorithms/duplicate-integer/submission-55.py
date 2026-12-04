# Hashset length: compare lengths of hashset and the array
# O(n), O(n) --> len() is O(1) in python
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        return len(nums) > len(set(nums))
        
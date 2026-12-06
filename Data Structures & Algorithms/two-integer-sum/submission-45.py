# Hashmap one pass: for every num, check if diff in the hashmap, add to hashmap
# O(n+n), O(n)
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(nums):
            diff = target - num
            if diff in seen:
                return [seen[diff],i]
            seen[num] = i
        return []
        
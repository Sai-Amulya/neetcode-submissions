# Hashmap two pass: copy to hashmap with indices and check if diff in hashmap and not the same index
# O(n+n), O(n)
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indices = {}
        for i,n in enumerate(nums):
            indices[n] = i
        for i,n in enumerate(nums):
            diff = target - n
            if diff in indices and indices[diff]!=i:
                return [i,indices[diff]]
        return []

        
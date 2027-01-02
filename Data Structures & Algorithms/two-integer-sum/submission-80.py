class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i, a in enumerate(nums):
            hashmap[a] = i
        for i, n in enumerate(nums):
            diff = target - n
            if diff in hashmap and i != hashmap[diff]:
                return [i,hashmap[diff]]
        return []
        
# Sorting: sort and check with previous. i starts from 1 to avoid out of bounds for i-1
# O(nlogn+n), O(1) or O(n)
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        for i in range(1, len(nums)):
            if nums[i] == nums[i-1]:
                return True
        return False
        
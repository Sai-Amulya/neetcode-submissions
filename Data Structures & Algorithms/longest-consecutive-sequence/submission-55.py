class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        res = 0
        nums.sort()
        i = 0
        curr = nums[0]
        length = 0
        while i < len(nums):
            if curr != nums[i]:
                curr = nums[i]
                length = 0
            while i < len(nums) and nums[i]==curr:
                i += 1
            curr += 1
            length += 1
            res = max(res,length)
        return res    
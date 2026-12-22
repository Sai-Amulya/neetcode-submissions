class Solution:
    def findMin(self, nums: List[int]) -> int:
        if not nums:
            return 0
        res = float("infinity")
        for num in nums:
            res = min(res,num)
        return res
        
        
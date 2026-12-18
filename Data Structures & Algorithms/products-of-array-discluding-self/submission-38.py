class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [0] * len(nums)
        zeros = 0
        prod = 1
        for num in nums:
            if num:
                prod *= num
            else:
                zeros += 1
        if zeros > 1: return res
        for i,n in enumerate(nums):
            if zeros: res[i] = 0 if n else prod
            else: res[i] = prod//n
        return res

       
        
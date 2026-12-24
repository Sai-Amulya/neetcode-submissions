class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros = 0
        prod = 1
        res = [0] * len(nums)
        for n in nums:
            if n:
                prod *= n
            else:
                zeros += 1
        if zeros > 1: return res
        for i,n in enumerate(nums):
            if zeros == 1:
                res[i] = 0 if n else prod
            elif zeros == 0:
                res[i] = prod//n
        return res


        
        
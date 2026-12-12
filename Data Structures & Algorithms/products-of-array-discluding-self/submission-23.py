class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [0]*n
        postfix = [0]*n
        res = []
        prod = 1
        n = len(nums)
        res = [0] * n
        prefix[0] = postfix[n-1] = 1
        for i in range(1, n):
            prod *= nums[i-1]
            prefix[i] = prod 
        prod = 1
        for i in range(n-2,-1,-1):
            prod *= nums[i+1]
            postfix[i] = prod
        for i in range(n):
            res[i] = prefix[i]*postfix[i]
        return res



        
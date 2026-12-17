class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [0] * n
        postfix = [0] * n
        res = [0] * n
        prod = 1
        for i in range(n):
            prefix[i] = prod
            prod = prod*nums[i]
        prod = 1
        for i in range(n-1,-1,-1):
            postfix[i] = prod
            prod = prod*nums[i]
        for i in range(n):
            res[i] = prefix[i] * postfix[i]
        return res

            



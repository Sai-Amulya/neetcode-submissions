class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [[0] for i in range(len(nums))]
        postfix = [[0] for i in range(len(nums))]
        prod = 1
        res = [[0] for i in range(len(nums))]
        prefix[0] = postfix[len(nums)-1] = 1

        for i in range(len(nums)):
            prefix[i] = prod 
            prod *= nums[i]
        prod = 1
        for i in range(len(nums)-1,-1,-1):
            postfix[i] = prod
            prod *= nums[i]
        for i in range(len(nums)):
            res[i] = prefix[i] * postfix[i]
        return res

        # for i in range(n):
        #     prefix[i] = prefix[i-1] * nums[i-1]
        # for i in range(n-1,-1,-1):
        #     postfix[i] postfix[i+1] * nums[i+1]
        
        
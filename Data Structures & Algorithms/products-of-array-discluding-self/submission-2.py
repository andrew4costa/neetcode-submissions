class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # create empty list of 1s, result
        res = [1] * (len(nums))

        # calculate prefix
        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
        postfix = 1
        for i in range(len(nums)-1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        return res
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        pre = 1
        for i in range(0, len(nums)-1):
            pre *= nums[i]
            res[i+1] = pre
        post = 1
        for i in range(0, len(nums)-1):
            post *= nums[len(nums)-1-i]
            res[len(nums)-2-i] *= post
        return res
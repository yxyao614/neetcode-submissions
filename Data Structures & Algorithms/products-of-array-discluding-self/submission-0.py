class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1]
        suffix = [1]
        product = 1
        for i in range(len(nums)-1):
            product *= nums[i]
            prefix.append(product)
        product = 1
        for i in range(len(nums)-1, 0, -1):
            product *= nums[i]
            suffix.append(product)
        res = []
        length = len(prefix)
        for i in range(length):
            res.append(prefix[i] * suffix[length-1-i])
        return res

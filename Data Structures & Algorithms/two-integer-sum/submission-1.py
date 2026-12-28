class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        found = {}
        for i in range(len(nums)):
            n = target - nums[i]
            if n in found:
                return [found[n], i]
            else:
                found[nums[i]] = i
class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) == 1: return nums[0]
        first = nums[0]
        last = nums[-1]
        if last > first: return nums[0]
        l, r = 0, len(nums)-1
        mid = (l+r) // 2 
        while l <= r:
            if nums[mid-1] > nums[mid]:
                return nums[mid]
            elif nums[mid] >= first:
                l = mid+1
            elif nums[mid] <= last:
                r = mid
            mid = (l+r) // 2 

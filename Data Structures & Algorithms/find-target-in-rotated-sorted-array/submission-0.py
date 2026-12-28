class Solution:
    def search(self, nums: List[int], target: int) -> int:

        def BinarySearch(nums, target):
            l, r = 0, len(nums)-1
            while l <= r:
                m = (l+r) // 2
                print(m)
                if nums[m] == target:
                    return m
                elif nums[m] < target:
                    l = m+1
                elif nums[m] > target:
                    r = m-1
            return -1

        l, r = 0, len(nums)-1
        while l < r:
            m = (l+r) // 2
            if nums[m] < nums[r]:
                r = m
            elif nums[m] > nums[r]:
                l = m+1
        pivot = l
        print(pivot)

        left = BinarySearch(nums[:pivot], target)
        if left != -1: return left
        right = BinarySearch(nums[pivot:len(nums)], target)
        if right != -1: return right + pivot
        else: return -1






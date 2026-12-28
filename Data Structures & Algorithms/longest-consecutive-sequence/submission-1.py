class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashSet = set(nums)
        print(hashSet)
        maxL = 0
        for i in range(len(nums)):
            if (nums[i]-1) not in hashSet:
                num = nums[i]
                L = 1
                while (num + 1) in hashSet:
                    L += 1
                    num += 1
                maxL = max(maxL, L)
        return maxL
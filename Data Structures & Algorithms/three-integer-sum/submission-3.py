class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        newNums = sorted(nums)
        res = []
        for i, n in enumerate(newNums):
            if i > 0 and newNums[i] == newNums[i-1]:
                continue
            l = i + 1
            r = len(newNums)-1
            while l < r and r < len(newNums):
                sum = -n
                if newNums[l] + newNums[r] == sum:
                    res.append([n, newNums[l], newNums[r]])
                    l += 1
                    r -= 1
                    while l < r and newNums[l] == newNums[l-1]:
                        l += 1
                elif newNums[l] + newNums[r] < sum:
                    l += 1
                elif newNums[l] + newNums[r] > sum:
                    r -= 1
        return res
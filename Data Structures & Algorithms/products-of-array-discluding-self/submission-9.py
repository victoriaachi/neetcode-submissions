class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1 for i in range(len(nums))]
        suffix = [1 for i in range(len(nums))]
        for i, val in enumerate(nums):
            if i == 0:
                prefix[i] = 1
                suffix[len(nums) - 1 - i] = 1
            else:
                prefix[i] = prefix[i-1] * nums[i - 1]
                suffix[len(nums) - 1 - i] = suffix[len(nums) - i ] * nums[len(nums) - i]
        res = []
        for i, val in enumerate(nums):
            res.append(prefix[i] * suffix[i])
        return res

            
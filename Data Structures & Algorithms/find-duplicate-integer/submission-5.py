class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        length = len(nums)
        num = 0
        for i, val in enumerate(nums):
            if nums[abs(nums[i])-1] <= 0:
                num = val
            else:
                nums[abs(nums[i])-1] *= -1
        return abs(num)
            
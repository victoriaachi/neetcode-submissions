class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length = len(nums)
        prefix = [0]*1000
        suffix = [0]*1000
        arr = [0]*length
        prefix[0] = 1
        suffix[length -1] = 1
        for i, val in enumerate(nums, start=1):
            prefix[i] = prefix[i-1]*nums[i-1]
            suffix[length - 1 - i] = suffix[length - i]*nums[length - i]
        print(prefix)
        print(suffix)
        for i, val in enumerate(nums):
            arr[i] = prefix[i] * suffix[i]
        return arr;
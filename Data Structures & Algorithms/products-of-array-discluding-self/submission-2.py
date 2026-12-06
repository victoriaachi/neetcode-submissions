class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1]*len(nums)
        suffix = [1]*len(nums)
        for i in range(len(nums)):
            if i == 0:
                prefix[i] = 1
                suffix[len(nums) - 1] = 1
            else:
                prefix[i] = prefix[i-1] * nums[i-1]
                suffix[len(nums) - 1 - i] = suffix[len(nums)- i] * nums[len(nums) -i]
        lst = [1]*len(nums)
        print(prefix);
        print(suffix)
        for i in range(len(nums)):
            lst[i] = prefix[i] * suffix[i]
        return lst

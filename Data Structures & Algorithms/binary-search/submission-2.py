class Solution:
    def search(self, nums: List[int], target: int) -> int:
        high = len(nums) - 1
        low = 0
        while (low <= high):
            average = int((high+low)/2)
            if nums[average] > target:
                high = average -1
            elif nums[average] < target:
                low = average + 1
            else:
                return average
        return -1
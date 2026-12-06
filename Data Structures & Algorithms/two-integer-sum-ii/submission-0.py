class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        length = len(numbers)
        start = 0
        end = length - 1
        while start < end:
            if numbers[start] + numbers[end] > target:
                end -= 1
            if numbers[start] + numbers[end] < target:
                start +=1
            if numbers[start] + numbers[end] == target:
                return [start+1, end+1]
            
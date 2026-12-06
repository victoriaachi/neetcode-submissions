class Solution:
    def maxArea(self, heights: List[int]) -> int:
        length = len(heights)
        front = heights[0]
        end = heights[length - 1]
        ifront = 0
        iend = length - 1
        maxvol = min(front, end)*(length - 1)
        while ifront < iend:
            volume = min(heights[ifront], heights[iend]) * abs(ifront-iend)
            if volume > maxvol:
                maxvol = volume
            if heights[ifront] <= heights[iend]:
                ifront += 1
            else:
                iend -= 1
        return maxvol
            

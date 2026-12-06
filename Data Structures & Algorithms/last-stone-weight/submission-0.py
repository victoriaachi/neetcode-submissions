class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones)
        while len(stones) > 1:
            first = heapq.heappop(stones)
            second = heapq.heappop(stones)
            diff = abs(first - second)
            heapq.heappush(stones,-1 * diff)
        stones.append(0)
        return abs(stones[0])

        # 2 2 3 4 6
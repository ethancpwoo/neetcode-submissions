import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-stone for stone in stones]
        heapq.heapify(stones)
        while len(stones) > 1:
            first = heapq.heappop(stones)
            second = heapq.heappop(stones)
            smashed = 0
            smashed = first - second
            if smashed != 0:
                heapq.heappush(stones, smashed)
        if len(stones) == 0:
            return 0
        else:
            return -stones[0]
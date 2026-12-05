import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.elements = [-num for num in nums]
        self.k = k

    def add(self, val: int) -> int:
        heapq.heappush(self.elements, -val)
        numk = heapq.nsmallest(self.k, self.elements)[-1]
        return -numk

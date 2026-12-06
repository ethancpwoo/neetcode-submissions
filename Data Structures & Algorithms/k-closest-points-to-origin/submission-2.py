import heapq
import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dists = [(math.sqrt((x)**2 + (y)**2), i) for i, (x, y) in enumerate(points)]
        heapq.heapify(dists)
        closest_points = []
        for idx in range(k): 
            closest_points.append(points[heapq.heappop(dists)[1]])
        return closest_points
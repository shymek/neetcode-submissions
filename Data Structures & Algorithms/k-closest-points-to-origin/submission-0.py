import math 
import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        res = []
        for p in points:
            dist = self.get_dist(p[0], p[1])
            heapq.heappush(distances, (-dist, p))
            if len(distances) > k:
                heapq.heappop(distances)
        return [x[1] for x in distances]

    def get_dist(self, x: int, y: int) -> int:
        return math.sqrt(x**2 + y**2)
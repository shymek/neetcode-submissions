class MedianFinder:

    def __init__(self):
        self.smallh = [] #max heap
        self.largeh = [] # min heap
        

    def addNum(self, num: int) -> None:
        heapq.heappush(self.smallh, -num)
        self.balance_if_needed()
        

    def findMedian(self) -> float:
        if len(self.smallh) > len(self.largeh):
            return - self.smallh[0]
        elif len(self.smallh) < len(self.largeh):
            return self.largeh[0]
        else:
            return (self.largeh[0] - self.smallh[0]) / 2

    def are_almost_equal(self) -> bool:
        return abs(len(self.smallh) - len(self.largeh)) <= 1

    def balance_if_needed(self) -> None:
        if self.smallh and self.largeh:
            if - self.smallh[0] > self.largeh[0]:
                val = - heapq.heappop(self.smallh)
                heapq.heappush(self.largeh, val)
    
        if not self.are_almost_equal():
            if len(self.smallh) > len(self.largeh):
                val = - heapq.heappop(self.smallh)
                heapq.heappush(self.largeh, val)
            else:
                val = heapq.heappop(self.largeh)
                heapq.heappush(self.smallh, -val)
        
        
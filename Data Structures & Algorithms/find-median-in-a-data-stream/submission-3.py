import heapq 

class MedianFinder:

    def __init__(self):
        self.median = 0
        self.length = 0 
        self.greater = []
        self.smaller = []
        heapq.heapify(self.greater)
        heapq.heapify(self.smaller)

    def addNum(self, num: int) -> None:
        if self.greater and num >= self.greater[0]:
            heapq.heappush(self.greater, num)
        else:
            heapq.heappush(self.smaller, -num)
            
        while len(self.smaller) > len(self.greater)+1:
            popped = heapq.heappop(self.smaller)
            heapq.heappush(self.greater, -popped)
        while len(self.greater) > len(self.smaller)+1:
            popped = heapq.heappop(self.greater)
            heapq.heappush(self.smaller, -popped)
        self.length += 1     
        
    def findMedian(self) -> float:
        if self.length % 2 == 1:
            if len(self.greater) > len(self.smaller):
                return self.greater[0]
            else:
                return -self.smaller[0]
        else:
            return (-self.smaller[0] + self.greater[0])/2.0

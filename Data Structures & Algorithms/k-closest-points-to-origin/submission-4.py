class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minHeap = []
        
        #heap takes first index by default
        for x,y in points:
            distance = (x - 0) ** 2 + (y-0) **2
            minHeap.append([distance,x,y])
        
        heapq.heapify(minHeap)
        res = []
        for _ in range(k):
            dist,x,y = heapq.heappop(minHeap)
            res.append([x,y])
        return(res)


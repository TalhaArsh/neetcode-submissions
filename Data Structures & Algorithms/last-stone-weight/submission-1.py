class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxheap = []
        heapq.heapify(maxheap)
        for s in stones:
            heapq.heappush(maxheap,-s)

        print(maxheap)

        while len(maxheap) > 1:
            y = -heapq.heappop(maxheap)
            x = -heapq.heappop(maxheap)
            if (x == y):
                continue
            if (x < y):
                newStone = y -x
                heapq.heappush(maxheap,-newStone)
        if maxheap:
            return - maxheap[0]
        return 0



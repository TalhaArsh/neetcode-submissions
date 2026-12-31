class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        minHeap = [] 
        heapq.heapify(minHeap)
        for n in nums:
            heapq.heappush(minHeap,n)
            k -= 1
            if k < 0 :
                heapq.heappop(minHeap)
                k += 1

        return minHeap[0]

        # 3 4 5
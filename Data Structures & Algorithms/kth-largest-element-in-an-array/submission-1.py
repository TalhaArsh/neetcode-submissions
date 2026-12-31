class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        minHeap = [-num for num in nums]
        heapq.heapify(minHeap)
        for _ in range(k):
            res = heapq.heappop(minHeap)
        return - res
        
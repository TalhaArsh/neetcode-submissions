class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.kLarge = k
        self.nums = []
        heapq.heapify(self.nums)
        for i in range(len(nums)):
            heapq.heappush(self.nums,-1 * nums[i])
        print(self.nums)

    def add(self, val: int) -> int:
        heapq.heappush(self.nums,-1 * val)
        temp = []
        for _ in range(self.kLarge - 1):
            temp.append(heapq.heappop(self.nums))
        returnElement = heapq.heappop(self.nums)
        for num in temp:
            heapq.heappush(self.nums,num)
        heapq.heappush(self.nums,returnElement)
        return -returnElement

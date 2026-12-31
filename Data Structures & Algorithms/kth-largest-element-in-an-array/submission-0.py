class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        freq = [0] * 2001

        for num in nums:
            freq[num + 1000] += 1

        for i in range(2000, -1, -1):
            k -= freq[i]

            if k <= 0:
                return i - 1000
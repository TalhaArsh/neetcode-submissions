class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l,r = 0,len(numbers) - 1

        while (l<r):
            if l > 0 and numbers[l] == numbers[l - 1]:
                l += 1
                continue
            if r < len(numbers) - 1 and numbers[r] == numbers[r + 1]:
                r -= 1
                continue
            sumVal= numbers[l] + numbers[r]
            if sumVal == target:
                return[l + 1, r+ 1]
            elif sumVal > target:
                r -= 1
            else:
                l += 1


        
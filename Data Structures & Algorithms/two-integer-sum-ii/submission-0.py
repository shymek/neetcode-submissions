class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        lo = 0
        hi = len(numbers) - 1

        while True:
            su = numbers[lo] + numbers[hi]
            if su == target:
                return [lo + 1, hi + 1]
            elif su < target:
                lo += 1
            else:
                hi -= 1

        
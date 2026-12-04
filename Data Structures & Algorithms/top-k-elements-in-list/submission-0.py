class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        for n in nums:
            frequency[n] = frequency.get(n, 0) +1
        # now that we have the frequency hashmap 
        # we can bucketsort it.
        arr = [[] for _ in range(len(nums))]
        result = []
        total = 0
        for ke, v in frequency.items():
            arr[v - 1].append(ke)
        for bucket in reversed(arr):
            # ok we are going backwards on the list... 
            # this is a list of lists but initially it's empty
            # so we check if bucket is empty, if not we take elements from it
            for x in bucket:
                # we are iterating over items and adding until result.len = k
                total += 1
                result.append(x)
                if total == k:
                    return result
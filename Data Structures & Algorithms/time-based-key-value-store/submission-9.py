class TimeMap:

    def __init__(self):
        self.elements = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.elements[key].append((timestamp, value))


    def get(self, key: str, timestamp: int) -> str:
        arr = self.elements.get(key, [])

        if not arr:
            return ""

        lo = 0
        hi = len(arr) - 1
        curr = None

        while lo <= hi:
            mid = int ((hi - lo) / 2 + lo)
            mid_el = arr[mid]

            if mid_el[0] <= timestamp:
                lo = mid + 1
                curr = mid_el
            else:
                hi = mid - 1
        
        if curr:
            return curr[1]
        else:
            return ""
            

class Task:
    def __init__(self, task_name: str, time: int):
        self.task_name = task_name
        self.time = time
        self.next_available_time = -1
    
    def __lt__(self, other):
        # deliberately reversed order for maxheap implementation ease
        return self.time > other.time

    def compute(self, time:int, n: int):
        self.time -= 1
        self.next_available_time = time + n

    def can_compute(self, time: int):
        return self.time > 0 and self.next_available_time <= time

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        mheap = []
        time = 0
        counted = defaultdict(int)
        queue = deque()

        for task in tasks:
            counted[task] += 1
        
        # ok we got each task counted, let's add them all to a max_heap
        for task_name, t in counted.items():
            task = Task(task_name, t)
            heapq.heappush(mheap, task)
        
        # ok we now have a heap of max task. now we have to go through the heap and queue
        # we tak from heap, decrement/increment, push to back of queue
        # we increment time
        # we check queue if the top task is available

        while mheap or queue:
            time += 1
            # get max from heap -> decrement it -> add to queue
            if mheap:
                task = heapq.heappop(mheap)
                task.compute(time, n)
                if task.time > 0:
                    queue.append(task)
            # if something on queue is ready then push it to the heap
            if queue:
                while queue and queue[0].can_compute(time):
                    heapq.heappush(mheap, queue.popleft())

        return time

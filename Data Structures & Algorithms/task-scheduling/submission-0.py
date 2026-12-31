class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        

        # do the maximum number of tasks from the heap
        # the time after which it can be added is after time + n
        # time can be started and we go through heap
        # block the value till


        heap = []

        counter = Counter(tasks)

        for key, val in counter.items():
            heap.append(-val)
        heapq.heapify(heap)
        timer = 0
        # print(heap)
        q = deque()
        while heap or q:

            timer+=1

            if not heap:
                timer = q[0][1]
            else:
                count = 1 + heapq.heappop(heap)
                if count:
                    q.append([count, timer+n])
            if q and q[0][1]==timer:
                heapq.heappush(heap, q.popleft()[0])
            # val, time = heapq.heappop(heap)
            
            
        return timer
            
            



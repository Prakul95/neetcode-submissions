class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = []

        for i in range(0, len(nums)):
            
            if k>0:
                heapq.heappush(self.heap, nums[i])
                k-=1 

            elif self.heap and self.heap[0]<=nums[i]:
                heapq.heappop(self.heap)
                heapq.heappush(self.heap, nums[i])
        
        self.k = k
        
        


    def add(self, val: int) -> int:
        if self.k>0:
            heapq.heappush(self.heap, val)
            self.k-=1

        elif self.heap and self.heap[0]<=val:
            heapq.heappop(self.heap)
            heapq.heappush(self.heap,val)
        
        return self.heap[0]

        

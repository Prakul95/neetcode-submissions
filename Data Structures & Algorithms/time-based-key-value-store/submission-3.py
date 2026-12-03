class TimeMap:

    def __init__(self):
        self.hashmap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        
        if key in self.hashmap:
            self.hashmap[key].append([timestamp, value])
        else:
            self.hashmap[key]=[[timestamp, value]]

    def get(self, key: str, timestamp: int) -> str:

        if key not in self.hashmap:
            return ""
        
        return self.binSearch(timestamp, self.hashmap[key])
    
    def binSearch(self, timestamp, arr):

        l = 0
        r = len(arr)-1
        ans = -1
        while l<=r:
            mid = l + (r-l)//2
            if arr[mid][0]<=timestamp:
                l = mid +1
                ans = mid
            else:
                r = mid -1
        return arr[ans][1] if ans!=-1 else ""

        
        

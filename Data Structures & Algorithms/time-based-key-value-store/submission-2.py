class TimeMap:

    def __init__(self):
        self.hashmap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        
        if key in self.hashmap:
            self.hashmap[key].append([timestamp, value])
        else:
            self.hashmap[key]=[[timestamp, value]]
        return

    def get(self, key: str, timestamp: int) -> str:

        if key not in self.hashmap:
            return ""
        # print(key, self.hashmap, timestamp, self.binSearch(timestamp, self.hashmap[key]))
        return self.binSearch(timestamp, self.hashmap[key])
    
    def binSearch(self, timestamp, arr):

        l = 0
        r = len(arr)-1
        # print(arr)
        res = -1
        while l<=r:
            mid = l + (r-l)//2
            if arr[mid][0]<=timestamp:
                res = mid
                l = mid + 1
            else:
                r = mid - 1
        # print(l, arr)
        return arr[res][1] if res!=-1 else ""

        
        

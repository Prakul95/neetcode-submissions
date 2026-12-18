class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        

        # rotting oranges

        # add them to the list and perform bfs on them independantly in 1 go
        # return when you have exausted the whole number of bananas

        # return -1 if bananas remain

        directions= [[0,1],[1,0],[-1,0],[0,-1]]

        rowLen = len(grid)
        colLen = len(grid[0])

        rotten_fruits = deque()

        fresh_fruits = 0

        for i in range(0, rowLen):
            for j in range(0, colLen):
                if grid[i][j]==2:
                    rotten_fruits.append([i,j])
                if grid[i][j]==1:
                    fresh_fruits+=1
        
        seen_set = set()
        time = 0
        while rotten_fruits:
            n = len(rotten_fruits)
            if fresh_fruits==0:
                return time
            for _ in range(0, n):
                r,c = rotten_fruits.popleft()

                if (r,c) in seen_set:
                    continue
                seen_set.add((r,c))

                for dr, dc in directions:
                    new_r = dr + r
                    new_c = dc + c

                    if 0<=new_r<rowLen and 0<=new_c<colLen and (new_r,new_c) not in seen_set and grid[new_r][new_c]==1:
                        grid[new_r][new_c] = 2
                        rotten_fruits.append([new_r,new_c])
                        fresh_fruits-=1
                        
            time+=1
        # print(time, fresh_fruits)
        if fresh_fruits==0:
            return time
        return -1
        








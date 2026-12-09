class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
          
        #   position
        # speed of the ith car, 
        # target miles
        # cars club together when arriving at the target
        # return number of these fleets
        # 1 - 3, will it catch up the cars ahead of it? 
        # it will catch up before 10.
        # so consider it the same car fleet.
        # speed = distance / time
        # (target-position)/speed = time
        # 3*2, 2*1,
        # start from reverse and find if the car fleet can reach the distance before 
        # catching up to something smaller


        # time = array 
        # whoever has a smaller time than the last will be a part of the same car fleet.

        stack = []
        positions = [[position[i], speed[i]] for i in range(0, len(position))]
        positions.sort(reverse=True)
        time = (target - positions[0][0])/positions[0][1]
        prev = time
        fleet = 1
        for i in range(1, len(positions)):
            time = (target - positions[i][0])/positions[i][1]
            if time>prev:
                fleet+=1
                prev = time
                
            # stack.append(time)
        return fleet

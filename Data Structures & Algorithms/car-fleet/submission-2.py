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

        # stack = []
        pair = [(p, s) for p, s in zip(position, speed)]
        pair.sort(reverse=True)
        prev = (target - pair[0][0])/pair[0][1]
        fleet = 1
        for i in range(1, len(pair)):
            time = (target - pair[i][0])/pair[i][1]
            if time>prev:
                fleet+=1
                prev = time
        
        return fleet

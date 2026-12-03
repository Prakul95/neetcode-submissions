class Solution:
    def isHappy(self, n: int) -> bool:
        
        seen_set = set()

        while n not in seen_set:
            # print(n)
            seen_set.add(n)
            temp = n
            new_n = 0
            while temp:
                new_n+=(temp%10)**2
                temp//=10
            
            n = new_n
            if n==1:
                return True
        return False
        


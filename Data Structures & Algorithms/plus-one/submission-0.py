class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        
        # given an integer array of digits, return the + 1 list
        # [0,0] = [0,1]
        # [9,9,9] = [1,0,0,0]

        # start from the last, and have a carry
        # if there is no carry, stop the comutation, else keep going.

        carry = 1

        for i in range(len(digits)-1, -1, -1):
            total = carry+digits[i]
            digits[i] = total%10
            carry = total //10
        
        if carry:
            digits = [1] + digits
        return digits
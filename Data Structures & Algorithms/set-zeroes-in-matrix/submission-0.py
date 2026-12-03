class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        
        rowLen = len(matrix)
        colLen = len(matrix[0])

        def set_zero(i,j):

            for a in range(0,colLen):
                if matrix[i][a]!=0:
                    matrix[i][a]="0"
            for b in range(0, rowLen):
                if matrix[b][j]!=0:
                    matrix[b][j] = "0"
            

        for i in range(0, rowLen):
            for j in range(0, colLen):
                if matrix[i][j]==0:
                    set_zero(i,j)
        
        for i in range(0,rowLen):
            for j in range(0, colLen):
                if matrix[i][j]=="0":
                    matrix[i][j]=0
        

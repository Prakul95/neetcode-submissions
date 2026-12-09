class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # create a dp two d, where each has an entry, only add one if you see a match else max(i,j+1), (i-1,j)
        # add a 1 to max max(i,j+1), (i-1,j) if s[i]==m[j] of dp[i][j]

        dp = [[0 for _ in range(len(text2)+1)] for _ in range(len(text1)+1)]
        # print(dp)
        for i in range(len(text1)-1,-1,-1):
            for j in range(len(text2)-1,-1,-1):
                if text1[i]==text2[j]:
                    dp[i][j]= 1 + dp[i+1][j+1]
                else:
                    dp[i][j] = max(dp[i+1][j], dp[i][j+1])
        # print(dp)
        return dp[0][0]


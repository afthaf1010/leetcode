class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        n=len(matrix)
        m=[[0]*n for _ in range(n)]
        m[0]=matrix[0]
        for i in range(1,n):
            for j in range(n):
                if j==0:
                    m[i][j]=matrix[i][j]+min(m[i-1][j],m[i-1][j+1])
                elif j==n-1:
                    m[i][j]=matrix[i][j]+min(m[i-1][j],m[i-1][j-1])
                else:
                    m[i][j]=matrix[i][j]+min(m[i-1][j],m[i-1][j+1],m[i-1][j-1])
        return min(m[-1])
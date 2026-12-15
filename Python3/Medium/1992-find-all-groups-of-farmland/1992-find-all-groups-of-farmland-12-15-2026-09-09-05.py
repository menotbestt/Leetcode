class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        R = len(land)
        C = len(land[0])
        
        def dfs(r,c):
            if r < 0 or c < 0 or r >= R or c >= C or land[r][c]==0:
                return
            
            land[r][c] = 0
            temp[0] = min(temp[0],r)
            temp[1] = min(temp[1],c)
            temp[2] = max(temp[2],r)
            temp[3] = max(temp[3],c)

            dfs(r+1,c)
            dfs(r,c+1)
            dfs(r-1,c)
            dfs(r,c-1)

        res = []
        for i in range(R):
            for j in range(C):
                if land[i][j]:
                    temp = [300,300,0,0]
                    dfs(i,j)
                    res.append(temp[:])
        return res
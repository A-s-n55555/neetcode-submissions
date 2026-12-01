class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row ,col = len(grid), len(grid[0])
        q= collections.deque()
        fresh = 0
        time = 0
        for r in range(row):
            for c in range(col):
                if grid[r][c] ==1:
                    fresh +=1
                if grid[r][c]==2:
                    q.append((r,c))
        
        adj = [[0,1],[0,-1],[1,0],[-1,0]]

        while fresh >0 and q:
            length = len(q)
            for r in range(length):
                r,c = q.popleft()
                for i,j in adj:
                    row = r+i
                    col = c+j
                    if (row in range(len(grid))
                        and col in range(len(grid[0]))
                        and grid[row][col] == 1
                    ):
                        grid[row][col]=2
                        q.append((row,col))
                        fresh -=1
            time += 1
        return time if fresh ==0 else -1


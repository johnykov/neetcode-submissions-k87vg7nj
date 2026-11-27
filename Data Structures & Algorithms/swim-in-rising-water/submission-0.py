class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        # rows,  cols, visited, pq, directions, 
        rows, cols = len(grid), len(grid[0])
        directions = [(1,0), (0,1), (-1,0), (0,-1)]
        visited = set([0,0])
        pq = [[grid[0][0],0,0]]

        while pq:
            t,r,c = heapq.heappop(pq)
            
            if r == rows - 1 and c == cols - 1:
                return t

            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if 0 > nr or nr == rows or 0 > nc or nc == cols or (nr,nc) in visited:
                    continue
                visited.add((nr,nc))
                heapq.heappush(pq, [max(t, grid[nr][nc]), nr, nc])


        
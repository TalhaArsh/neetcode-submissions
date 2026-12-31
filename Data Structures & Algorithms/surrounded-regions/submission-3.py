class Solution:
    def solve(self, board: List[List[str]]) -> None:
        visited = set () #store coordinates that we do not chnage
        directions = [(1,0), (0,1), (0,-1), (-1,0)]
        queue = deque()
        rows,cols = len(board), len(board[0])

        #check cols [X,0] and [x, -1]:
        for i in range(rows):
            if board[i][0] == 'O':
                queue.append((i,0))
                visited.add((i,0))
            if board[i][-1] == 'O':
                queue.append((i,cols - 1))  
                visited.add((i,cols - 1)) 
        for i in range(cols):
            if board[0][i] == 'O':
                queue.append((0,i))
                visited.add((0,i))
            if board[-1][i] == 'O':
                queue.append((rows - 1,i))  
                visited.add((rows - 1,i)) 
        
        while queue:
            r,c = queue.popleft()
            for x,y in directions:
                dx,dy = r + x, c + y
                if dx >= 0 and dx < rows and dy >= 0 and dy < cols and (dx,dy) not in visited and board[dx][dy] == 'O':
                    queue.append((dx,dy))
                    visited.add((dx,dy))

        for r in range(rows):
            for c in range(cols):
                if (r,c) not in visited:
                    board[r][c] = 'X'
                    
            
                
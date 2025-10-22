# tic_tac_toe
bord_size = int(input("Enter grid size: "))
game_cnt=0
bord_grid = [[' ' for _ in range(bord_size)] for _ in range(bord_size)] 

def bord_validity(x,y,grid):
    global game_cnt
    if 0 <= x <= bord_size and 0 <= y <= bord_size and grid[x-1][y-1] == ' ':
        game_cnt+=1
        return True
    return False    
    
def print_bord(bord):
    for row in bord:
        print(' | '.join((str(item) for item in row)))
        print()
    
def check_winner(play,row,col,bord_grid):
    return ((all(cell == play for cell in bord_grid[row-1]))
    or (all(bord_grid[r][col-1] == play for r in range(len(bord_grid))))
    or (all(bord_grid[i][i] == play for i in range(len(bord_grid)))))


while True:
    if game_cnt %2 == 0:
        xi, xj =map(int,input("Player X, make a move: ").split())
        if not bord_validity(xi,xj,bord_grid):
            print("Invalid location. Try again")
            continue
        bord_grid[xi-1][xj-1] = 'X'    
        print_bord(bord_grid)

        if check_winner('X',xi,xj,bord_grid):
            print("Play X win")
            break            
    elif  game_cnt %2 != 0:   
        oi, oj =map(int,input("Player O, make a move: ").split())
        if not bord_validity(oi,oj,bord_grid):
            print("Invalid location. Try again")
            continue
        bord_grid[oi-1][oj-1] = 'O'    
        print_bord(bord_grid)
        #game_cnt+=1
        if check_winner('O',oi,oj,bord_grid):
            print("Play O win")
            break
    if game_cnt == bord_size**2:
        print("The game is tie")
        break
def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def check_winner(board, mark):
    # rows, cols, diagonals
    for i in range(3):
        if all(board[i][j] == mark for j in range(3)): return True
        if all(board[j][i] == mark for j in range(3)): return True
    if board[0][0] == board[1][1] == board[2][2] == mark: return True
    if board[0][2] == board[1][1] == board[2][0] == mark: return True
    return False

def board_full(board):
    return all(board[i][j] != " " for i in range(3) for j in range(3))

def tic_tac_toe():
    board = [[" " for _ in range(3)] for _ in range(3)]
    current_mark = "X"
    
    print("Welcome to Tic-Tac-Toe!")
    print_board(board)
    
    while True:
        print(f"Player {current_mark}'s turn.")
        try:
            row = int(input("Enter row (0,1,2): "))
            col = int(input("Enter column (0,1,2): "))
        except ValueError:
            print("Invalid input. Use numbers 0 to 2.")
            continue
        
        if not (0 <= row <= 2 and 0 <= col <= 2):
            print("Row and column must be between 0 and 2.")
            continue
        if board[row][col] != " ":
            print("That cell is already taken. Choose another.")
            continue
        
        board[row][col] = current_mark
        print_board(board)
        
        if check_winner(board, current_mark):
            print(f"Player {current_mark} wins!")
            break
        if board_full(board):
            print("It's a tie!")
            break
        
        # switch player
        current_mark = "O" if current_mark == "X" else "X"
    
    print("Game over.")

if __name__ == "__main__":
    tic_tac_toe()

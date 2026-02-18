# Mercado, Lhouer - console
# Console-based Tic Tac Toe

# Display the board
def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

# Check winner
def check_winner(board, player):
    # rows
    for row in board:
        if all(cell == player for cell in row):
            return True
    
    # columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    
    # diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    
    if all(board[i][2-i] == player for i in range(3)):
        return True
    
    return False

# Check full board
def board_full(board):
    return all(cell != " " for row in board for cell in row)

# Main game loop
def play_game():
    board = [[" "]*3 for _ in range(3)]
    current_player = "X"

    while True:
        print_board(board)
        print(f"Player {current_player}, enter row and column (0-2):")

        try:
            row = int(input("Row: "))
            col = int(input("Column: "))
        except ValueError:
            print("Invalid input, numbers only.")
            continue

        if row not in range(3) or col not in range(3):
            print("Invalid position. Try again.")
            continue

        if board[row][col] != " ":
            print("That spot is taken!")
            continue

        board[row][col] = current_player

        if check_winner(board, current_player):
            print_board(board)
            print(f"Player {current_player} wins!")
            break

        if board_full(board):
            print_board(board)
            print("It's a draw!")
            break

        current_player = "O" if current_player == "X" else "X"

play_game()

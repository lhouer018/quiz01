# Mercado Lhouer_GUI
import tkinter as tk
from tkinter import messagebox

current_player = "X"
board = [[" "]*3 for _ in range(3)]

def check_winner(player):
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

def button_click(r, c):
    global current_player

    if board[r][c] != " ":
        return
    
    board[r][c] = current_player
    buttons[r][c].config(text=current_player)

    if check_winner(current_player):
        messagebox.showinfo("Game Over", f"Player {current_player} wins!")
        reset_game()
        return

    if all(board[i][j] != " " for i in range(3) for j in range(3)):
        messagebox.showinfo("Game Over", "It's a draw!")
        reset_game()
        return

    current_player = "O" if current_player == "X" else "X"

def reset_game():
    global board, current_player
    board = [[" "]*3 for _ in range(3)]
    current_player = "X"
    for r in range(3):
        for c in range(3):
            buttons[r][c].config(text="")

root = tk.Tk()
root.title("Tic Tac Toe")

buttons = [[None]*3 for _ in range(3)]

for r in range(3):
    for c in range(3):
        buttons[r][c] = tk.Button(root, text="", font=("Arial", 24), width=5, height=2,
                                  command=lambda r=r, c=c: button_click(r, c))
        buttons[r][c].grid(row=r, column=c)

root.mainloop()

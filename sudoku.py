import tkinter as tk
from tkinter import messagebox

def is_valid(board,num,row,col):
    if num in board[row]: return False

    for i in range(9):
        if num == board[i][col]: return False

    x = row//3
    y = col//3

    for i in range(x,x+3):
        for i in range(y,y+3):
            if board[x][y] == num : return False

    return True

def solve_board(board):
    row, col = None, None
    for i in range(9):
        for j in range(9):
            if board[i][j]==0: row , col = i , j

    if row is None: return True

    for i in range(1,10):
        if is_valid(board,i,row,col):
            board[row][col]=i
            if solve_board(board):
                return True
            board[row][col]=0
    return False

# board = [[5, 3, 0, 0, 7, 0, 0, 0, 0],
#         [6, 0, 0, 1, 9, 5, 0, 0, 0],
#         [0, 9, 8, 0, 0, 0, 0, 6, 0],
#         [8, 0, 0, 0, 6, 0, 0, 0, 3],
#         [4, 0, 0, 8, 0, 3, 0, 0, 1],
#         [7, 0, 0, 0, 2, 0, 0, 0, 6],
#         [0, 6, 0, 0, 0, 0, 2, 8, 0],
#         [0, 0, 0, 4, 1, 9, 0, 0, 5],
#         [0, 0, 0, 0, 8, 0, 0, 7, 9]]

# board =[]
#
# for i in range(9):
#     rowInp=[]
#     print('Enter elements of row: ',i+1)
#     for i in range(9):
#         a = input()
#         rowInp.append(a)
#     board.append(rowInp)
#
# if solve_board(board):
#     for i in board:
#         print(i)
#
# else:print('No Solution Available')

class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Solver")

        self.entries = [[None for _ in range(9)] for _ in range(9)]

        for i in range(9):
            for j in range(9):
                e = tk.Entry(root, width=3, font=('Arial', 18), justify='center')
                e.grid(row=i, column=j, padx=2, pady=2)
                self.entries[i][j] = e

        solve_button = tk.Button(root, text="Solve", command=self.solve_puzzle)
        solve_button.grid(row=9, column=0, columnspan=9, pady=10)

    def get_board(self):
        board = []
        for i in range(9):
            row = []
            for j in range(9):
                val = self.entries[i][j].get()
                if val == '' or not val.isdigit():
                    row.append(0)
                else:
                    row.append(int(val))
            board.append(row)
        return board

    def update_board(self, board):
        for i in range(9):
            for j in range(9):
                self.entries[i][j].delete(0, tk.END)
                if board[i][j] != 0:
                    self.entries[i][j].insert(0, str(board[i][j]))

    def solve_puzzle(self):
        board = self.get_board()
        if solve_board(board):
            self.update_board(board)
        else:
            messagebox.showerror("Error", "No solution found!")

if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuGUI(root)
    root.mainloop()
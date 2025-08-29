"""
Sudoku Solver using Backtracking & NumPy
----------------------------------------

Algorithm (Backtracking):

1. Find the first empty cell (represented by 0).
2. Try placing numbers 1–9 in that cell:
   a) Check if the number is valid in the row, column, and 3x3 subgrid.
   b) If valid, place the number and recursively try to solve the rest of the board.
   c) If the board cannot be solved, remove the number (backtrack) and try the next one.
3. Repeat until the board is completely filled (solution found) or no valid number can be placed (unsolvable).

Key Functions:
- is_valid(board, row, col, num): Checks if placing `num` at (row, col) is valid.
- solve(board): Uses backtracking to fill the Sudoku board.

Skills practiced:
- NumPy array manipulation
- Logical constraints checking
- Recursive backtracking
"""

import numpy as np

board = np.array([
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
])

def is_valid(board, row, col, num) : 
    if num in board[row, :] : #takes entire row
       return False
    if num in board[:, col] :
       return False
    
    r,c = (row // 3) * 3, (col // 3) * 3 # row // 3 tells which block is the row in and * 3 takes us at the starting of the block
    if num in board[r : r + 3, c : c + 3]:
       return False
    return True

def solve(board):
   for row in range(9):
      for col in range(9):
         if(board[row,col]) == 0 :
            for num in range(1,10):
               if is_valid(board,row,col,num) :
                  board[row,col] = num # place the number
                  if solve(board) : # Recurse
                     return True
                  board[row,col] = 0 # Backtrack undo
            return False
   return True

print("Original Puzzle : ")
print(board)


if solve(board):
   print("\nSolved Puzzle : ")
   print(board)
else :
   print("No Solution Exists.")
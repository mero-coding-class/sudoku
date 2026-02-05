import tkinter as tk
from tkinter import messagebox

# Function to validate entry input (only 1-9, single digit)
def validate_input(value):
    if value == "":
        return True
    if len(value) > 1:
        return False
    if value in "123456789":
        return True
    return False

# Sudoku puzzle that will be shown to the player
puzzle = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

# Correct solution for the puzzle
solution = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9]
]

# Store original puzzle (unchangeable cells)
original_puzzle = [row[:] for row in puzzle]

# Create a 2D list to store input fields
input_fields = []

# Create main window
window = tk.Tk()
window.title("Sudoku Game for Students")
window.geometry("700x800")
window.configure(bg="#E8F4F8")

# Register validation function
vcmd = (window.register(validate_input), '%S')

# Title
title = tk.Label(window, text="SUDOKU PUZZLE", font=("Arial", 20, "bold"), bg="#E8F4F8", fg="#2C3E50")
title.pack(pady=8)

# Instructions
instructions = tk.Label(window, text="Fill in the empty cells with numbers 1-9\nEach row, column, and 3x3 box should have all numbers 1-9", 
                       font=("Arial", 10), bg="#E8F4F8", fg="#34495E")
instructions.pack(pady=3)

# Frame for Sudoku grid
grid_frame = tk.Frame(window, bg="#2C3E50", padx=1, pady=1)
grid_frame.pack(pady=10)

# Create the Sudoku grid with input fields
for row in range(9):
    input_fields.append([])
    row_frame = tk.Frame(grid_frame, bg="#2C3E50")
    if row % 3 == 0 and row != 0:
        row_frame.pack(pady=(2, 0))
    else:
        row_frame.pack()
    
    for col in range(9):
        # Create entry field with validation
        entry = tk.Entry(row_frame, width=4, font=("Arial", 16, "bold"), 
                        justify=tk.CENTER, bd=1, relief=tk.SOLID,
                        validate='key', validatecommand=vcmd)
        
        # Add thick borders for 3x3 boxes
        if col % 3 == 0:
            entry.pack(side=tk.LEFT, padx=(2 if col == 0 else 1, 1), pady=1)
        else:
            entry.pack(side=tk.LEFT, padx=1, pady=1)
        
        # If cell already has a number, display it and disable editing
        if puzzle[row][col] != 0:
            entry.insert(0, str(puzzle[row][col]))
            entry.configure(state=tk.DISABLED, bg="#BDC3C7", fg="#2C3E50")
        else:
            entry.configure(bg="#ECF0F1", fg="#2C3E50")
        
        input_fields[row].append(entry)

# Function to get current state of puzzle from input fields
def get_player_puzzle():
    player_puzzle = []
    for row in range(9):
        player_row = []
        for col in range(9):
            value = input_fields[row][col].get()
            if value == "":
                player_row.append(0)
            else:
                player_row.append(int(value))
        player_puzzle.append(player_row)
    return player_puzzle

# Function to check if player's answer is correct
def check_answer():
    player_puzzle = get_player_puzzle()
    
    # Check if all cells are filled
    all_filled = True
    for row in range(9):
        for col in range(9):
            if player_puzzle[row][col] == 0:
                all_filled = False
                break
    
    if not all_filled:
        messagebox.showinfo("Sudoku Game", "Please fill all the empty cells first!")
        return
    
    # Check if player's answer matches the solution
    correct = True
    for row in range(9):
        for col in range(9):
            if player_puzzle[row][col] != solution[row][col]:
                correct = False
                break
    
    if correct:
        messagebox.showinfo("Sudoku Game", "🎉 Correct! You solved the puzzle!\nWonderful job! 🌟")
    else:
        messagebox.showwarning("Sudoku Game", "❌ There are mistakes!\nCheck your numbers carefully and try again.")

# Function to reset the game
def reset_game():
    for row in range(9):
        for col in range(9):
            if original_puzzle[row][col] == 0:
                input_fields[row][col].delete(0, tk.END)

# Function to show the solution
def show_solution():
    for row in range(9):
        for col in range(9):
            if original_puzzle[row][col] == 0:
                input_fields[row][col].delete(0, tk.END)
                input_fields[row][col].insert(0, str(solution[row][col]))

# Button frame
button_frame = tk.Frame(window, bg="#E8F4F8")
button_frame.pack(pady=10)

# Check Answer button
check_btn = tk.Button(button_frame, text="✓ Check Answer", command=check_answer, 
                     font=("Arial", 11, "bold"), bg="#27AE60", fg="white", 
                     padx=12, pady=8, relief=tk.RAISED, bd=2)
check_btn.pack(side=tk.LEFT, padx=4)

# Reset Game button
reset_btn = tk.Button(button_frame, text="↻ Reset Game", command=reset_game, 
                     font=("Arial", 11, "bold"), bg="#E67E22", fg="white", 
                     padx=12, pady=8, relief=tk.RAISED, bd=2)
reset_btn.pack(side=tk.LEFT, padx=4)

# Show Solution button
show_btn = tk.Button(button_frame, text="? Show Solution", command=show_solution, 
                    font=("Arial", 11, "bold"), bg="#3498DB", fg="white", 
                    padx=12, pady=8, relief=tk.RAISED, bd=2)
show_btn.pack(side=tk.LEFT, padx=4)

# Footer message
footer = tk.Label(window, text="Have fun solving! Remember: Each row, column, and box needs numbers 1-9", 
                 font=("Arial", 9, "italic"), bg="#E8F4F8", fg="#7F8C8D")
footer.pack(pady=5)

# Start the game
window.mainloop()

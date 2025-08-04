# Tic-Tac-Toe AI with Minimax Algorithm

import math

# Initialize board
board = [' ' for _ in range(9)]

# Display the board
def print_board():
    print()
    for row in [board[i*3:(i+1)*3] for i in range(3)]:
        print('| ' + ' | '.join(row) + ' |')
    print()

# Check for winner
def check_winner(b, player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # cols
        [0, 4, 8], [2, 4, 6]              # diagonals
    ]
    for cond in win_conditions:
        if b[cond[0]] == b[cond[1]] == b[cond[2]] == player:
            return True
    return False

# Check if board is full
def is_draw(b):
    return ' ' not in b

# Get available moves
def available_moves(b):
    return [i for i, spot in enumerate(b) if spot == ' ']

# Minimax algorithm
def minimax(b, is_maximizing):
    if check_winner(b, 'O'):
        return 1
    elif check_winner(b, 'X'):
        return -1
    elif is_draw(b):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for move in available_moves(b):
            b[move] = 'O'
            score = minimax(b, False)
            b[move] = ' '
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for move in available_moves(b):
            b[move] = 'X'
            score = minimax(b, True)
            b[move] = ' '
            best_score = min(score, best_score)
        return best_score

# AI move
def ai_move():
    best_score = -math.inf
    move = None
    for i in available_moves(board):
        board[i] = 'O'
        score = minimax(board, False)
        board[i] = ' '
        if score > best_score:
            best_score = score
            move = i
    board[move] = 'O'

# Main game loop
def play_game():
    print("Welcome to Tic-Tac-Toe! You're X, AI is O.")
    print_board()

    while True:
        # Human move
        try:
            move = int(input("Your move (0-8): "))
            if board[move] != ' ':
                print("Invalid move! Try again.")
                continue
        except (ValueError, IndexError):
            print("Please enter a number from 0 to 8.")
            continue

        board[move] = 'X'
        print_board()

        if check_winner(board, 'X'):
            print("🎉 You win!")
            break
        elif is_draw(board):
            print("It's a draw!")
            break

        # AI move
        print("AI is thinking...")
        ai_move()
        print_board()

        if check_winner(board, 'O'):
            print("😈 AI wins! Better luck next time.")
            break
        elif is_draw(board):
            print("It's a draw!")
            break

# Start game
play_game()

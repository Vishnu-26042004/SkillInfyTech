import math

# --- Print the board ---
def print_board(board):
    print("\n")
    for row in board:
        print(" | ".join(row))
    print("\n")

# --- Check for winner ---
def check_winner(board):
    for i in range(3):
        # Check rows and columns
        if board[i][0] == board[i][1] == board[i][2] != " ":
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != " ":
            return board[0][i]
    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] != " ":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]
    return None

# --- Check if board is full (draw) ---
def is_full(board):
    for row in board:
        if " " in row:
            return False
    return True

# --- Minimax Algorithm ---
def minimax(board, depth, is_maximizing):
    winner = check_winner(board)
    if winner == "O":
        return 1
    elif winner == "X":
        return -1
    elif is_full(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "O"
                    score = minimax(board, depth + 1, False)
                    board[i][j] = " "
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "X"
                    score = minimax(board, depth + 1, True)
                    board[i][j] = " "
                    best_score = min(score, best_score)
        return best_score

# --- AI Move (O) ---
def ai_move(board):
    best_score = -math.inf
    move = None
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "O"
                score = minimax(board, 0, False)
                board[i][j] = " "
                if score > best_score:
                    best_score = score
                    move = (i, j)
    if move:
        board[move[0]][move[1]] = "O"

# --- Main Game ---
def play_game():
    board = [[" "]*3 for _ in range(3)]
    print("🎮 Tic-Tac-Toe: You (X) vs AI (O)")
    print("Positions: row and column as 0, 1, or 2\n")
    print_board(board)

    while True:
        # Player move
        move = input("Enter your move (row col) or 'exit': ")
        if move.lower() == "exit":
            print("👋 Goodbye!")
            break

        try:
            r, c = map(int, move.split())
            if r not in [0,1,2] or c not in [0,1,2]:
                print("❌ Invalid input! Use 0, 1, or 2.")
                continue
            if board[r][c] != " ":
                print("❌ That cell is already taken!")
                continue
            board[r][c] = "X"
        except:
            print("⚠️ Invalid format! Example: 1 2")
            continue

        print_board(board)

        # Check for player win
        if check_winner(board) == "X":
            print("🎉 You win! Well played!")
            break
        if is_full(board):
            print("🤝 It's a draw!")
            break

        # AI move
        print("AI is thinking...")
        ai_move(board)
        print_board(board)

        # Check for AI win
        if check_winner(board) == "O":
            print("🤖 AI wins! Better luck next time.")
            break
        if is_full(board):
            print("🤝 It's a draw!")
            break

# Run the game
if __name__ == "__main__":
    play_game()
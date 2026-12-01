import random

def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)


def check_winner(board, player):
    # Rows
    for row in board:
        if all(cell == player for cell in row):
            return True

    # Columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    # Diagonals
    if all(board[i][i] == player for i in range(3)):
        return True

    if all(board[i][2 - i] == player for i in range(3)):
        return True

    return False


def is_draw(board):
    return all(cell != " " for row in board for cell in row)


def minimax(board, is_ai):
    if check_winner(board, "O"):
        return 1

    if check_winner(board, "X"):
        return -1

    if is_draw(board):
        return 0

    if is_ai:
        best_score = -float("inf")

        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "O"
                    score = minimax(board, False)
                    board[i][j] = " "
                    best_score = max(best_score, score)

        return best_score

    else:
        best_score = float("inf")

        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "X"
                    score = minimax(board, True)
                    board[i][j] = " "
                    best_score = min(best_score, score)

        return best_score


def ai_move(board):
    best_score = -float("inf")
    best_move = None

    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "O"
                score = minimax(board, False)
                board[i][j] = " "

                if score > best_score:
                    best_score = score
                    best_move = (i, j)

    return best_move


def tic_tac_toe():
    board = [[" " for _ in range(3)] for _ in range(3)]

    print("Welcome to Tic-Tac-Toe!")
    print("You are X | AI is O")
    print("Enter row and column numbers from 0 to 2.\n")

    while True:
        print_board(board)

        # Player's move
        while True:
            try:
                row = int(input("Enter row (0-2): "))
                col = int(input("Enter column (0-2): "))

                if row not in range(3) or col not in range(3):
                    print("Invalid position! Try again.")
                elif board[row][col] != " ":
                    print("Cell already occupied! Try again.")
                else:
                    break

            except ValueError:
                print("Please enter valid numbers.")

        board[row][col] = "X"

        if check_winner(board, "X"):
            print_board(board)
            print("Congratulations! You win!")
            break

        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            break

        # AI move
        print("\nAI is thinking...")

        row, col = ai_move(board)
        board[row][col] = "O"

        if check_winner(board, "O"):
            print_board(board)
            print("AI wins!")
            break

        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            break


tic_tac_toe()

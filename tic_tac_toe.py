import math

def print_board(board):
    for i in range(3):
        print(" | ".join(board[i]))
        if i < 2:
            print("---------")

def check_winner(board, player):
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True

        if all(board[j][i] == player for j in range(3)):
            return True

    if all(board[i][i] == player for i in range(3)):
        return True

    if all(board[i][2-i] == player for i in range(3)):
        return True

    return False


def minimax(board, depth, is_maximizing):

    if check_winner(board, "O"):
        return 10 - depth

    if check_winner(board, "X"):
        return depth - 10

    if all(board[i][j] != " " for i in range(3) for j in range(3)):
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


def ai_move(board):
    best_score = -math.inf
    best_move = None

    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "O"

                score = minimax(board, 0, False)

                board[i][j] = " "

                if score > best_score:
                    best_score = score
                    best_move = (i, j)

    print("AI Agent is thinking...")
    return best_move


def tic_tac_toe():

    board = [[" " for _ in range(3)] for _ in range(3)]

    print("WELCOME TO TIC TAC TOE")
    print("You are X")
    print("AI Agent is O")

    while True:

        # Human player's turn
        print_board(board)
        print("Your turn (Player X)")

        try:
            row = int(input("Enter row (0-2): "))
            col = int(input("Enter column (0-2): "))

        except ValueError:
            print("Invalid input! Enter numbers only.")
            continue

        if row not in range(3) or col not in range(3):
            print("Invalid move! Try again.")
            continue

        if board[row][col] != " ":
            print("Position already occupied! Try again.")
            continue

        board[row][col] = "X"

        if check_winner(board, "X"):
            print_board(board)
            print("Congratulations! You win!")
            break

        if all(board[i][j] != " " for i in range(3) for j in range(3)):
            print_board(board)
            print("It's a draw!")
            break

        # AI Agent's turn
        print("\nAI Agent's turn")

        move = ai_move(board)
        row, col = move

        board[row][col] = "O"

        print("AI Agent selected:", row, col)

        if check_winner(board, "O"):
            print_board(board)
            print("AI Agent wins!")
            break

        if all(board[i][j] != " " for i in range(3) for j in range(3)):
            print_board(board)
            print("It's a draw!")
            break


# Start the game
if __name__ == "__main__":
    tic_tac_toe()

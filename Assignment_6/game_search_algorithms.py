import random

def winner(b):
    wins = [(0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)]

    for a, c, d in wins:
        if b[a] == b[c] == b[d] != " ":
            return b[a]
    return None


def minimax(b, player):
    if winner(b) == "X":
        return 1
    if winner(b) == "O":
        return -1
    if " " not in b:
        return 0

    scores = []
    for i in range(9):
        if b[i] == " ":
            b[i] = player
            next_player = "O" if player == "X" else "X"
            scores.append(minimax(b, next_player))
            b[i] = " "

    return max(scores) if player == "X" else min(scores)


def alphabeta(b, player, alpha, beta):
    if winner(b) == "X":
        return 1
    if winner(b) == "O":
        return -1
    if " " not in b:
        return 0

    scores = []
    for i in range(9):
        if b[i] == " ":
            b[i] = player
            next_player = "O" if player == "X" else "X"
            score = alphabeta(b, next_player, alpha, beta)
            b[i] = " "
            scores.append(score)

            if player == "X":
                alpha = max(alpha, score)
            else:
                beta = min(beta, score)

            if beta <= alpha:
                break

    return max(scores) if player == "X" else min(scores)


def heuristic(b):
    score = 0
    for a, c, d in [(0,1,2), (3,4,5), (6,7,8),
                    (0,3,6), (1,4,7), (2,5,8),
                    (0,4,8), (2,4,6)]:
        line = [b[a], b[c], b[d]]
        if "O" not in line:
            score += line.count("X")
        if "X" not in line:
            score -= line.count("O")
    return score


def mcts(b):
    results = {}

    for i in range(9):
        if b[i] == " ":
            wins = 0
            for j in range(100):
                board = b.copy()
                board[i] = "X"
                player = "O"

                while winner(board) is None and " " in board:
                    moves = [k for k in range(9) if board[k] == " "]
                    move = random.choice(moves)
                    board[move] = player
                    player = "X" if player == "O" else "O"

                if winner(board) == "X":
                    wins += 1

            results[i] = wins

    return max(results, key=results.get)


def display(b):
    for i in range(0, 9, 3):
        print(b[i], "|", b[i+1], "|", b[i+2])
    print()


def ai_move(b, choice):
    best_move = None
    best_score = -100

    for i in range(9):
        if b[i] == " ":
            b[i] = "X"

            if choice == 1:
                score = minimax(b, "O")
            elif choice == 2:
                score = alphabeta(b, "O", -2, 2)
            elif choice == 3:
                score = heuristic(b)
            else:
                b[i] = " "
                continue

            b[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    if choice == 4:
        best_move = mcts(b)

    return best_move


# Main game
board = [" "] * 9

print("1. Minimax")
print("2. Alpha-Beta")
print("3. Heuristic Search")
print("4. MCTS")

choice = int(input("Choose algorithm: "))

while winner(board) is None and " " in board:

    move = ai_move(board, choice)
    board[move] = "X"
    print("AI move:")
    display(board)

    if winner(board) == "X":
        print("AI wins!")
        break

    if " " not in board:
        break

    move = int(input("Enter your position (1-9): ")) - 1

    while move < 0 or move > 8 or board[move] != " ":
        move = int(input("Choose an empty position (1-9): ")) - 1

    board[move] = "O"
    display(board)

    if winner(board) == "O":
        print("You win!")
        break

if winner(board) is None:
    print("Draw!")

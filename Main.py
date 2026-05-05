import random

board = [" " for _ in range(9)]
player_score = 0
ai_score = 0

def print_board():
    print("\n")
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("--+---+--")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("--+---+--")
    print(f"{board[6]} | {board[7]} | {board[8]}")
    print("\n")

def check_winner(p):
    wins = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    return any(board[a]==board[b]==board[c]==p for a,b,c in wins)

def is_draw():
    return " " not in board

def ai_move():
    empty = [i for i in range(9) if board[i] == " "]
    return random.choice(empty)

def reset():
    global board
    board = [" " for _ in range(9)]

print("=== Tic Tac Toe vs AI ===")

while True:
    reset()
    player = "X"

    while True:
        print_board()

        if player == "X":
            try:
                move = int(input("Your move (0-8): "))
            except:
                print("Invalid input")
                continue

            if move not in range(9) or board[move] != " ":
                print("Invalid move")
                continue

            board[move] = "X"

            if check_winner("X"):
                print_board()
                print("🎉 You Win!")
                player_score += 1
                break

            player = "O"

        else:
            move = ai_move()
            board[move] = "O"
            print(f"AI chose {move}")

            if check_winner("O"):
                print_board()
                print("🤖 AI Wins!")
                ai_score += 1
                break

            player = "X"

        if is_draw():
            print_board()
            print("😐 Draw!")
            break

    print(f"\nScore -> You: {player_score} | AI: {ai_score}")

    again = input("Play again? (y/n): ").lower()
    if again != "y":
        print("Thanks for playing!")
        break

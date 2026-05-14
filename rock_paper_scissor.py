while True:

    player1 = input("enter your choice : ")
    player2 = input("enter your choice : ")

    if player1 not in ["rock", "paper", "scissor"] or player2 not in ["rock", "paper", "scissor"]:
        print("enter valid choice")

    elif player1 == player2:
        print("It's a Tie")

    elif (
        (player1 == "rock" and player2 == "scissor") or
        (player1 == "paper" and player2 == "rock") or
        (player1 == "scissor" and player2 == "paper")
    ):
        print("player1 wins")

    else:
        print("player2 wins")

    playagain = input("do you want to play again? (yes/no): ")

    if playagain == "no":
        print("thanks for playing")
        break

import random, sys

print("ROCK, PAPER, SCISSORS")

#Score variables
wins = 0
losses = 0
ties = 0

while True:
    print("%s Wins, %s Losses, %s Ties" % (wins,losses,ties))
    while True:
        print("Enter Your Move: (r)ock (p)aper (s)cissors or (q)uit")
        p_choice = input("> " )
        if p_choice == "q":
            sys.exit()
        if p_choice == "r" or p_choice == "p" or p_choice == "s":
            break
        print("pls enter p, r, s, or q")

    if p_choice == "r":
        print("ROCK versus...")
    elif p_choice == "p":
        print("PAPER versus...")
    elif p_choice == "s":
        print("SCISSORS versus..")
    think = random.randint(1,3)
    if think == 1:
        c_choice = "r"
        print("ROCK")
    elif think == "2":
        c_choice = "p"
        print("PAPER")
    elif think == "3":
        c_choice = "s"
        print("SCISSORS")

    if p_choice == c_choice:
        print("It's a Tie!!!")
        ties += 1
    elif p_choice == "r" and c_choice == "s":
        print("You Win!")
        wins += 1
    elif p_choice == "r" and c_choice == "p":
        print("You Lose!")
        losses += 1
    elif p_choice == "p" and c_choice == "r":
        print("You Win!")
        wins += 1
    elif p_choice == "p" and c_choice == "s":
        print("You Lose!")
        losses += 1
    elif p_choice == "s" and c_choice == "p":
        print("You Win!")
        wins += 1
    elif p_choice == "s" and c_choice == "r":
        print("You Lose!")
        losses += 1        
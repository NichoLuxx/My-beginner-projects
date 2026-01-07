import random as rd
import sys

print('ROCK, PAPER, SCISSORS')

wins = 0
losses = 0
ties = 0

#game loop
while True:
    print("%s wins, %s ties, %s losses" % (wins,ties,losses))
    print("Pick either rock(\"r), paper(\"p),  scissors(\"s) or quit(\"q)")
    #the player input loop
    while True:
        player_choice = str(input("enter choice: "))
        #if player enters "q" its quits the program
        if player_choice == "q":
            sys.exit()
        if player_choice == "r" or "p" or "s":
            break

    if player_choice == "r":
        print("rock versus... ")
    elif player_choice == "p":
        print("paper versus... ")
    elif player_choice == "s":
        print("scissors versus... ")
        

    rn = rd.randint(1,3)
    if rn == 1:
        computer_choice = "r"
        print("rock")
    elif rn == 2:
        computer_choice = "p"
        print("paper")
    elif rn == 3:
        computer_choice = "s"
        print("scissors")
    
    if computer_choice == player_choice:
        print("its a tie")
        ties+=1
    elif computer_choice == "r" and player_choice == "p":
        print("you win")
        wins+=1
    elif computer_choice == "p" and player_choice == "s":
        print("you win")
        wins+=1
    elif computer_choice == "s" and player_choice == "r":
        print("you win")
        wins+=1
    elif computer_choice == "p" and player_choice == "r":
        print("you lose ")
        losses+=1
    elif computer_choice == "s" and player_choice == "p":
        print("you lose")
        losses+=1
    elif computer_choice == "r" and player_choice == "s":
        print("you lose")
        losses+=1
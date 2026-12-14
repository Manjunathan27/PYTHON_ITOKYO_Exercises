print("Snakes and Ladders")
print("Two players race to square 100")
first_player_name=input("Enter the First Player: ")
second_player_name=input("Enter the Second Player: ")
print("First Player: ",first_player_name)
print("Second Player: ",second_player_name)
player_position=0
player_die_value=int(input("Enter player die [1-6]: "))
print("Player roll: ",player_die_value)
computer_die_value=int(input("Enter computer die [1-6]: "))
print("Computer roll: ",computer_die_value)

print("\n")
print("Setup and rolls")
print("First Player: ",first_player_name)
print("Second Player: ",second_player_name)
print("Player roll: ",player_die_value)
print("Computer roll: ",computer_die_value)


#Displaying the Matchup between two players (You_do_Day2_1)

matchup_line=first_player_name+ " vs "+second_player_name
print("\n")
print("Matchup: ",matchup_line) 

#Displaying the positions of both the players (You_do_Day2_2)
print("\n")
print("Starting positions")
player_position=0
computer_position=0
print(first_player_name+": ",player_position)
print(second_player_name+": ",computer_position)

#Displaying the goal square to the players (You_do_Day2_3)

GOAL_SQUARE = 100
print("Goal square: ",GOAL_SQUARE)

#Identify the player who is going to play first (You_do_Day2_4)

active_side = first_player_name

#Displaying the preview following with the turn 

print("Next turn: "+ active_side+ " (die ",player_die_value,")")
print("Following turn: "+second_player_name+"(die ",computer_die_value,")")

#Check Maya's first board entry (We_do_game_Q01)

player_roll=int(input("Enter Maya's die [1-6]: "))
if(player_roll==1):
    player_position=player_roll
    print(first_player_name," enters: ","0 ->",player_position)
print("Positions: ",first_player_name," ",player_position,",",second_player_name," ",computer_position)
print("\n")
#Check Computer's first board entry (We_do_game_Q02)

computer_roll=int(input("Enter Computer's die [1-6]: "))
if(computer_roll==1):
    computer_position=computer_roll
    print(second_player_name," enters: ","0 ->",computer_position)
print("Positions: ",first_player_name," ",player_position,",",second_player_name," ",computer_position)
print("\n")
#Keep both positions across another round (We_do_gmae_Q03)

player_roll=int(input("Enter Maya's die [1-6]: "))
print(first_player_name," moves: ",player_position," ->",player_position+player_roll)
player_position=player_position+player_roll
print("Positions: ",first_player_name," ",player_position,",",second_player_name," ",computer_position)
print("\n")

computer_roll=int(input("Enter Computer's die [1-6]: "))
print(second_player_name," moves: ",computer_position," ->",computer_position+computer_roll)
computer_position=computer_position+computer_roll
print("Positions: ",first_player_name," ",player_position,",",second_player_name," ",computer_position)
print("\n")

#(We_do_game_Q04)
player_position=97
computer_position=92
print("Finish-rule check")
GOAL_SQUARE=100
player_roll=int(input("Enter Maya's die [1-6]: "))
if(player_position+player_roll>GOAL_SQUARE):
    print("Maya at ",player_position,": overshoot")
print("Positions: ",first_player_name," ",player_position,",",second_player_name," ",computer_position)
print("\n")

#(We_do_game_Q05)
print("Finish-rule check")
player_roll=int(input("Enter Maya's die [1-6]: "))
if(player_position+player_roll==GOAL_SQUARE):
    player_position=player_position+player_roll
    print("Maya at ",player_position,"wins at ",player_position)
print("Positions: ",first_player_name," ",player_position,",",second_player_name," ",computer_position)
print("\n")

#Continue the main game with Maya’s next turn(You_do_game_Q01)
player_position=7
computer_position=7
print("Main game resumes")
player_roll=int(input("Enter Maya's die [1-6]: "))
print(first_player_name," moves: ",player_position," ->",player_position+player_roll)
player_position=player_position+player_roll
print("Positions: ",first_player_name," ",player_position,",",second_player_name," ",computer_position)
print("\n")

#Continue with the computer’s next turn (You_d0_game_2)
computer_roll=int(input("Enter Computer's die [1-6]: "))
print(second_player_name," moves: ",computer_position," ->",computer_position+computer_roll)
computer_position=computer_position+computer_roll
print("Positions: ",first_player_name," ",player_position,",",second_player_name," ",computer_position)
print("\n")

#Track both sides through one more round(You_do_game_3)
player_roll=int(input("Enter Maya's die [1-6]: "))
print(first_player_name," moves: ",player_position," ->",player_position+player_roll)
player_position=player_position+player_roll
print("Positions: ",first_player_name," ",player_position,",",second_player_name," ",computer_position)
computer_roll=int(input("Enter Computer's die [1-6]: "))
print(second_player_name," moves: ",computer_position," ->",computer_position+computer_roll)
computer_position=computer_position+computer_roll
print("Positions: ",first_player_name," ",player_position,",",second_player_name," ",computer_position)
print("\n")

#Check a computer overshoot(You_do_game_4)
player_position=94
computer_position=98
print("Finish-rule check")
GOAL_SQUARE=100
computer_roll=int(input("Enter Computer's die [1-6]: "))
if(computer_position+computer_roll>GOAL_SQUARE):
    print("Computer at ",player_position,": overshoot")
print("Positions: ",first_player_name," ",player_position,",",second_player_name," ",computer_position)
print("\n")

#draw the outerbox(We_do_game_4)
for k in range
for i in range(1,37):
    for j in range(1,85):
        if i==1 or i==36:
            print('-',end=" ")
        elif j==1 or j==84:
            print("|",end=" ")
        else:
            print(" ",end=" ")
    print()
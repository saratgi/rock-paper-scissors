# Rock beats Scissors
# Scissors beat Paper
# Paper beats Rock

import random

choices = {
    1: "✊",
    2: "✋",
    3: "✌️",
}

print("""
===================
Rock Paper Scissors
===================
""")

menu = f"""
1) {choices[1]}
2) {choices[2]}
3) {choices[3]}
\nPick a number between 1 and 3: """

while True:
    try:
        player = int(input(menu))
        
        if player in choices:
            break
        else:
            print("\nInvalid choice. Please choose a number between 1 and 3")

    except ValueError:
          print("\nPlease enter a number.")
            
computer = random.randint(1, 3)

print("\nYou chose:", choices[player])
print("Computer chose:", choices[computer])

if player == computer:
     print("\nIt's a tie!")
elif player == 1 and computer == 2:
     print("\nThe computer won!")
elif player == 1 and computer == 3:
     print("\nYou won!")
elif player == 2 and computer == 1:
     print("\nYou won!")
elif player == 2 and computer == 3:
     print("\nThe computer won!")
elif player == 3 and computer == 1:
     print("\nThe computer won!")
elif player == 3 and computer == 2:
     print("\nYou won!")
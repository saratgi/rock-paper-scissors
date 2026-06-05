# Scissors cuts Paper
# Paper covers Rock
# Rock crushes Lizard
# Lizard poisons Spock
# Spock smashes Scissors
# Scissors decapitates Lizard
# Lizard eats Paper
# Paper disproves Spock
# Spock vaporizes Rock
# Rock crushes Scissors

import random

choices = {
    1: "✊",
    2: "✋",
    3: "✌️",
    4: "🦎",
    5: "🖖"
}

print("""
================================
Rock Paper Scissors Lizard Spock
================================
""")

menu = f"""
1) {choices[1]}
2) {choices[2]}
3) {choices[3]}
4) {choices[4]}
5) {choices[5]}
\nPick a number between 1 and 5: """

while True:
    try:
        player = int(input(menu))
        
        if player in choices:
            break
        else:
            print("\nInvalid choice. Please choose a number between 1 and 5")

    except ValueError:
          print("\nPlease enter a number.")
            
computer = random.randint(1, 5)

print(f"\nYou chose: {choices[player]}")
print(f"Computer chose: {choices[computer]}")

winning_moves = {
     1: [3, 4],
     2: [1, 5],
     3: [2, 4],
     4: [2, 5],
     5: [1, 3]
}

if player == computer:
     print("\nIt's a tie!")
elif computer in winning_moves[player]:
     print("\nYou win! 🥳")
else:
     print("\nThe computer wins!")
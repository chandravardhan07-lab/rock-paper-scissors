import random

choices = ["rock", "paper", "scissors"]

print("=================================")
print("     ROCK PAPER SCISSORS")
print("=================================")

while True:
    user = input("\nEnter Rock, Paper, or Scissors: ").lower()

    if user not in choices:
        print("Invalid choice! Please enter Rock, Paper, or Scissors.")
        continue

    computer = random.choice(choices)

    print("\nYou chose:", user)
    print("Computer chose:", computer)

    if user == computer:
        print("It's a Tie!")

    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("🎉 You Win!")

    else:
        print("💻 Computer Wins!")

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("\nThank you for playing!")
        break
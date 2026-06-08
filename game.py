import random

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0

# Store user's previous moves
user_history = []

while True:
    user = input("\nChoose Rock, Paper, Scissors (or quit): ").lower()

    if user == "quit":
        break

    if user not in choices:
        print("Invalid choice!")
        continue

    user_history.append(user)

    # AI Prediction
    if len(user_history) > 2:
        predicted_move = max(set(user_history),
                             key=user_history.count)

        # Counter move
        if predicted_move == "rock":
            computer = "paper"
        elif predicted_move == "paper":
            computer = "scissors"
        else:
            computer = "rock"
    else:
        computer = random.choice(choices)

    print("Computer chose:", computer)

    # Winner logic
    if user == computer:
        print("Draw!")
    elif (
        (user == "rock" and computer == "scissors") or
        (user == "paper" and computer == "rock") or
        (user == "scissors" and computer == "paper")
    ):
        print("You Win!")
        user_score += 1
    else:
        print("Computer Wins!")
        computer_score += 1

    print(f"Score -> You: {user_score} | Computer: {computer_score}")

print("\nFinal Score")
print(f"You: {user_score}")
print(f"Computer: {computer_score}")
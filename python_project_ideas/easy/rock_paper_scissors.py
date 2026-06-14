import random

user_wins = 0
computer_wins = 0

options = ['rock', 'paper', 'scissors']

while True:
    user_input = input(
        "\nType Rock(r)/Paper(p)/Scissors(s) or q to quit: "
    ).lower()

    if user_input == 'q':
        break

    # Chuyển ký tự ngắn thành đầy đủ
    if user_input == 'r':
        user_input = 'rock'
    elif user_input == 'p':
        user_input = 'paper'
    elif user_input == 's':
        user_input = 'scissors'

    if user_input not in options:
        print("Invalid choice!")
        continue

    computer_pick = random.choice(options)

    print(f"Computer picked {computer_pick}")

    if user_input == computer_pick:
        print("Draw!")

    elif (
        (user_input == 'rock' and computer_pick == 'scissors')
        or
        (user_input == 'paper' and computer_pick == 'rock')
        or
        (user_input == 'scissors' and computer_pick == 'paper')
    ):
        print("You won!")
        user_wins += 1

    else:
        print("You lost!")
        computer_wins += 1

    print(f"Score: You {user_wins} - {computer_wins} Computer")

print("\n===== FINAL SCORE =====")
print(f"You won {user_wins} times.")
print(f"Computer won {computer_wins} times.")
print("Goodbye!")
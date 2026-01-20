import random

def play_game():
    levels = {
        1: {"max": 10, "chances": 5},
        2: {"max": 50, "chances": 7},
        3: {"max": 100, "chances": 10}
    }

    current_level = 1
    total_score = 0

    while current_level <= 3:
        print(f"\n🔹 LEVEL {current_level}")
        max_number = levels[current_level]["max"]
        chances = levels[current_level]["chances"]

        secret_number = random.randint(1, max_number)
        print(f"I have selected a number between 1 and {max_number}")
        print(f"You have {chances} chances (type 'exit' to quit)")

        win = False

        for attempt in range(1, chances + 1):
            user_input = input(f"Attempt {attempt}: ")

            if user_input.lower() == "exit":
                return total_score

            if not user_input.isdigit():
                print("❗ Please enter a valid number.")
                continue

            guess = int(user_input)

            if guess == secret_number:
                print("🎉 Correct! Level Completed.")
                score = (chances - attempt + 1) * 10
                total_score += score
                print(f"🏆 Level Score: {score}")
                win = True
                break
            elif guess < secret_number:
                print("📉 Too Low!")
            else:
                print("📈 Too High!")

        if win:
            current_level += 1
        else:
            print(f"\n❌ You failed! The number was {secret_number}")
            print("🔁 Retrying the same level...")

    print("\n🏆 You completed all levels!")
    return total_score


print("🎮 Welcome to Number Guessing Game 🎮")

while True:
    final_score = play_game()
    print(f"\n🎯 Your Total Score: {final_score}")

    choice = input("\nDo you want to play again? (yes/no): ").lower()

    if choice != "yes":
        print("👋 Thanks for playing! See you again 😊")
        break

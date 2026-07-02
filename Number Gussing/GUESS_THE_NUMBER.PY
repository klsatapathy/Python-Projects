import random
import time

def welcome_banner():
    print("=" * 50)
    print(" 🧩  WELCOME TO THE LOGICAL NUMBER GUESSER  🧩 ")
    print("=" * 50)
    print("The rules are simple: Guess the secret number.")
    print("But wait... can you beat the computer's optimal algorithm?\n")

def computer_optimal_guess(low, high, target):
    """Simulates a Binary Search algorithm guessing the number."""
    attempts = 0
    while low <= high:
        attempts += 1
        guess = (low + high) // 2  # Optimal mid-point logic
        if guess == target:
            return attempts
        elif guess < target:
            low = guess + 1
        else:
            high = guess - 1
    return attempts

def play_game():
    welcome_banner()
    
    # Game parameters
    lower_bound = 1
    upper_bound = 100
    secret_number = random.randint(lower_bound, upper_bound)
    
    print(f"I'm thinking of a number between {lower_bound} to {upper_bound}.")
    print("Let's see how many attempts you take.\n")
    
    player_attempts = 0
    start_time = time.time()
    
    # Player loop
    while True:
        try:
            player_guess = int(input("Enter your guess: "))
            player_attempts += 1
            
            if player_guess < lower_bound or player_guess > upper_bound:
                print(f"❌ Out of bounds! Please guess between {lower_bound} to {upper_bound}.")
                continue
                
            if player_guess == secret_number:
                end_time = time.time()
                duration = round(end_time - start_time, 2)
                print(f"\n🎉 Correct! You found it in {player_attempts} attempts.")
                print(f"⏱️ Time taken: {duration} seconds.")
                break
            elif player_guess < secret_number:
                print("📉 Too low! Try a higher number.")
            else:
                print("📈 Too high! Try a lower number.")
        except ValueError:
            print("⚠️ Invalid input. Please enter a valid integer logic.")

    # Computer computation loop (Binary Search demonstration)
    print("\n" + "-"*40)
    print("🤖 AI Opponent calculation running...")
    time.sleep(1)
    
    ai_attempts = computer_optimal_guess(lower_bound, upper_bound, secret_number)
    print(f"🤖 The Computer used Binary Search and found it in {ai_attempts} attempts.")
    print("-"*40 + "\n")
    
    # Logic Outcome Summary
    if player_attempts < ai_attempts:
        print("🏆 Masterclass! You beat the optimal search algorithm!")
    elif player_attempts == ai_attempts:
        print("🤝 Brilliant minds think alike. You matched the optimal algorithm!")
    else:
        print("💡 The Binary Search algorithm won this time. Keep sharpening your logic!")

if __name__ == "__main__":
    play_game()

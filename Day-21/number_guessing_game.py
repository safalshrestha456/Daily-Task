# ============================================================================
# Day 21: Interactive Number Guessing Game
# Topic: Python Control Flow, Randomization, Loops & Functions
# ============================================================================

import random
import time


def get_difficulty_settings(choice):
    """
    Returns (max_range, max_attempts, score_multiplier) based on user level choice.
    """
    settings = {
        "1": {"level": "Easy", "range": 50, "attempts": 10, "multiplier": 1.0},
        "2": {"level": "Medium", "range": 100, "attempts": 7, "multiplier": 1.5},
        "3": {"level": "Hard", "range": 200, "attempts": 5, "multiplier": 2.5},
    }
    return settings.get(choice, settings["2"])


def provide_proximity_hint(guess, secret):
    """
    Provide hot/cold proximity hints to give player engaging feedback.
    """
    diff = abs(guess - secret)
    if diff == 0:
        return "🎯 EXACT MATCH!"
    elif diff <= 3:
        return "🔥 BURNING HOT! You are within 3 numbers!"
    elif diff <= 10:
        return "🌡️ WARM! You are within 10 numbers."
    elif diff <= 25:
        return "❄️ COOL. You are within 25 numbers."
    else:
        return "🧊 FREEZING COLD! Far off target."


def play_game_round(level_choice="2", simulated_guesses=None):
    """
    Execute a single round of the Number Guessing Game.
    Supports interactive input as well as simulated test runs.
    """
    config = get_difficulty_settings(level_choice)
    max_num = config["range"]
    max_attempts = config["attempts"]
    secret_number = random.randint(1, max_num)

    print("\n" + "=" * 60)
    print(f"       NUMBER GUESSING GAME - {config['level'].upper()} MODE")
    print(f"  Guess a secret integer between 1 and {max_num}")
    print(f"  You have {max_attempts} attempts. Good luck!")
    print("=" * 60)

    attempts_used = 0
    won = False
    guess_history = []

    # If automated/simulated guesses provided
    sim_index = 0

    while attempts_used < max_attempts:
        attempts_used += 1
        remaining = max_attempts - attempts_used

        if simulated_guesses is not None:
            if sim_index < len(simulated_guesses):
                guess = simulated_guesses[sim_index]
                sim_index += 1
                print(f"[Attempt {attempts_used}/{max_attempts}] Guess: {guess}")
            else:
                print("Simulated guesses finished.")
                break
        else:
            try:
                user_input = input(f"\n[Attempt {attempts_used}/{max_attempts}] Enter guess (1-{max_num}) or 'q' to quit: ").strip()
                if user_input.lower() == 'q':
                    print("Game aborted by player.")
                    return False, 0
                guess = int(user_input)
            except ValueError:
                print("❌ Invalid input! Please enter a valid integer.")
                attempts_used -= 1  # Do not penalize invalid input
                continue

        guess_history.append(guess)

        if guess < 1 or guess > max_num:
            print(f"⚠️ Warning: {guess} is out of bounds (1-{max_num})!")
            continue

        if guess == secret_number:
            won = True
            break
        elif guess < secret_number:
            print(f"⬆️ TOO LOW! The secret number is higher.")
            print(f"   Hint: {provide_proximity_hint(guess, secret_number)}")
        else:
            print(f"⬇️ TOO HIGH! The secret number is lower.")
            print(f"   Hint: {provide_proximity_hint(guess, secret_number)}")

        print(f"   Remaining attempts: {remaining}")

    print("\n" + "-" * 60)
    if won:
        score = int((max_attempts - attempts_used + 1) * 100 * config["multiplier"])
        print(f"🎉 CONGRATULATIONS! You guessed the secret number {secret_number} in {attempts_used} attempts!")
        print(f"🏆 Final Score: {score} points")
    else:
        score = 0
        print(f"💀 GAME OVER! You ran out of attempts.")
        print(f"The secret number was: {secret_number}")

    print(f"Your guess trajectory: {guess_history}")
    print("-" * 60 + "\n")
    return won, score


def main():
    """
    Main loop allowing replay and level selection.
    """
    print("Welcome to the Python Terminal Number Guesser!")
    print("1. Easy (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard (1-200, 5 attempts)")
    choice = input("Select difficulty (1-3) [default: 2]: ").strip() or "2"
    play_game_round(choice)


if __name__ == "__main__":
    main()

def play_round(low, high):
    """Play one game. Returns the number of attempts taken."""
    secret = random.randint(low, high)
    attempts = 0
    history = []  # list of all guesses

    while True:
        guess = get_valid_guess(low, high)
        attempts += 1
        history.append(guess)

        if guess < secret:
            print("Too low! Try a higher number.")
        elif guess > secret:
            print("Too high! Try a lower number.")
        else:
            print(f"Correct! You got it in {attempts} attempts.")
            print("Your guesses:", history)
            return attempts
import random
def play_hangman():
    words = ["python", "coding", "hangman", "programming", "developer"]
    secret_word = random.choice(words)
    guessed_letters = set()
    incorrect_guesses = 0
    max_incorrect = 6
    
    print("Welcome to Hangman!")
    print(f"The word has {len(secret_word)} letters.")
    
    while incorrect_guesses < max_incorrect:
        # Display current state
        display = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "
        
        print(f"\nWord: {display}")
        print(f"Incorrect guesses remaining: {max_incorrect - incorrect_guesses}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        
        # Check for win
        if all(letter in guessed_letters for letter in secret_word):
            print(f"\nCongratulations! You guessed the word: {secret_word}")
            return
        
        # Get player input
        guess = input("Guess a letter: ").lower().strip()
        
        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue
        
        guessed_letters.add(guess)
        
        # Check if correct
        if guess in secret_word:
            print("Correct!")
        else:
            incorrect_guesses += 1
            print("Wrong!")
    
    print(f"\nGame over! The word was: {secret_word}")
if __name__ == "__main__":
    play_hangman()
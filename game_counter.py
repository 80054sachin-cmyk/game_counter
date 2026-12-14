
import os
import random
import re
from collections import Counter


def play_number_guessing_game():
    print("\n=== NUMBER GUESSING GAME ===")
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10

    print(f"Maine 1 se 100 ke beech ek number socha hai. Aapke paas {max_attempts} attempts hain.")

    while attempts < max_attempts:
        user_input = input("Apna guess enter karein: ").strip()

        if not user_input.isdigit():
            print("Kripya 1 se 100 ke beech ek valid number dalein.")
            continue

        guess = int(user_input)
        attempts += 1

        if guess < secret_number:
            print(f"Too low! Bache hue attempts: {max_attempts - attempts}")
        elif guess > secret_number:
            print(f"Too high! Bache hue attempts: {max_attempts - attempts}")
        else:
            score = max(10, (max_attempts - attempts + 1) * 10)
            print(f"Badhai ho! Aapne {attempts} attempts mein sahi number guess kar liya.")
            print(f"Aapka score: {score}")
            return

    print(f"Game over! Sahi number tha: {secret_number}. Score: 0")


def count_word_frequency():
    print("\n=== WORD COUNTER & FREQUENCY ANALYZER ===")
    file_path = input("Text file ka path/naam enter karein (jaise sample.txt): ").strip()

    if not os.path.isfile(file_path):
        print("File nahi mili! Kripya sahi file path check karein.")
        return

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read().lower()

        words = re.findall(r"\b[a-z0-9']+\b", content)
        if not words:
            print("File khali hai ya ismein koi readable words nahi hain.")
            return

        word_counts = Counter(words)
        print(f"\nTotal words: {len(words)}")
        print(f"Unique words: {len(word_counts)}")
        print("\nTop words frequency:")
        for word, count in word_counts.most_common(10):
            print(f"  {word}: {count}")

    except Exception as e:
        print(f"File padhne mein error aayi: {e}")


def main():
    while True:
        print("\n--- PROJECT 02 MENU ---")
        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("Option chunein (1/2/3): ").strip()

        if choice == "1":
            play_number_guessing_game()
        elif choice == "2":
            count_word_frequency()
        elif choice == "3":
            print("Program band kar rahe hain. Dhanyavaad!")
            break
        else:
            print("Galat choice! Kripya 1, 2, ya 3 chunein.")


if __name__ == "__main__":
    main()
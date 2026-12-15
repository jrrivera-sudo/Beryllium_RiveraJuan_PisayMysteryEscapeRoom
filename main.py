import sys
from game_system import solve_current_puzzle
from game_system import view_attempts
from game_system import view_progress
from game_system import get_current_puzzle
from game_system import run_puzzle
from game_system import escape_puzzles


def display_menu():
    user_choice = "0"
    while user_choice != "4":
        print("====================================")
        print("      PISAY MYSTERY ESCAPE ROOM     ")
        print("====================================")
        print("1. View Puzzle Progress")
        print("2. Solve Current Puzzle")
        print("3. View Incorrect Attempts")
        print("4. Exit Game")
        print("====================================")
        user_choice = input ("Enter your choice: ").strip()
        print(" ")

        if user_choice == "1":
            view_progress()
        elif user_choice == "2":
            solve_current_puzzle()
        elif user_choice == "3":
            view_attempts()
        elif user_choice == "4":
            print("Exiting the game. Goodbye!")
            sys.exit()
        else:
            print("Invalid choice. Please try again.")
            print(" ")
            user_choice = input("Enter your choice: ")
            print(" ")

display_menu()
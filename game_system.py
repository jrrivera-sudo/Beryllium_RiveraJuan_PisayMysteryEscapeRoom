from cipher_puzzle import CipherPuzzle
from code_vault import CodeVault
from logic_puzzle import LogicPuzzle


cipher_puzzle = CipherPuzzle()
code_vault = CodeVault()
logic_puzzle = LogicPuzzle()
        

escape_puzzles = [cipher_puzzle, logic_puzzle, code_vault]



def run_puzzle(puzzle):
    print()
    puzzle.display_puzzle()
    print()
    user_answer = input("Enter your answer: ")

    is_solved = puzzle.check_answer(user_answer)
    if is_solved:
        print("Correct! Puzzle solved.")
        print("=" * 40)
    else:
        attempts = puzzle.get_attempts()
        print("Incorrect answer.")
        print(f"Incorrect attempts: {attempts} | Remaining attempts: {3 - attempts}")
        if puzzle.is_locked_out():
            print("SECURITY WARNING: Maximum attempts reached! This puzzle is permanently locked.")
    return is_solved


def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle
    return None

def view_progress():
    print("===== PUZZLE PROGRESS =====")
    print(" ")

    for puzzle in escape_puzzles:
        if puzzle.get_status():
            print(f"{puzzle.puzzle_name}: SOLVED")
        elif puzzle == get_current_puzzle() and not puzzle.is_locked_out():
            print(f"{puzzle.puzzle_name}: AVAILABLE")
        elif puzzle.is_locked_out():
            print(f"{puzzle.puzzle_name}: SECURITY LOCKED")    
        else:
            print(f"{puzzle.puzzle_name}: LOCKED")

def view_attempts():
    print("===== INCORRECT ATTEMPTS =====")
    print(" ")
    total_incorrect_attempts = 0
    for puzzle in escape_puzzles:
        print(f"{puzzle.puzzle_name}: {puzzle.get_attempts()} attempts made.")
        total_incorrect_attempts += puzzle.get_attempts()
    print(" ")
    print("----------------------------")
    print(f"Total incorrect attempts: {total_incorrect_attempts}")

def solve_current_puzzle():

    get_current_puzzle()
    if get_current_puzzle() == None:
            print("Success, you have solved all the puzzles!")
            print("====================================")
            print("         ESCAPE SUCCESSFUL!         ")
            print(  "You have unlocked the laboratory! ")
            print("====================================")
            print(" ")
            return
    elif get_current_puzzle().is_locked_out():
            print("SECURITY WARNING: You have been locked out of this puzzle.")
            print(" ")
            return

    elif get_current_puzzle() != None:
        is_solved = run_puzzle(get_current_puzzle())

        if is_solved == True:
                if get_current_puzzle() != None:
                    print("There is another puzzle available to solve.")
                    print("Going to the next puzzle...")
                    print(" ")
                else:
                    print("Success, you have solved all the puzzles!")
                    print("====================================")
                    print("         ESCAPE SUCCESSFUL!         ")
                    print(  "You have unlocked the laboratory! ")
                    print("====================================")
                    print(" ")
                    return
                
        else:
            print("returning to the main menu...")
            print(" ") 
        
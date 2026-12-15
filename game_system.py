from cipher_puzzle import CipherPuzzle
from code_vault import CodeVault
from logic_puzzle import LogicPuzzle

def run_puzzle():
    code_vault = CodeVault()
    logic_puzzle = LogicPuzzle()
    cipher_puzzle = CipherPuzzle()

    escape_puzzles = [cipher_puzzle, logic_puzzle, code_vault]

    for puzzle in escape_puzzles:
        print(f"{puzzle}. {puzzle.display_puzzle()}")

run_puzzle()

from escape_puzzle import EscapePuzzle

class CodeVault(EscapePuzzle):
    def __init__(self):
        super().__init__("Final Security Lock", "5152")

    def display_puzzle(self):
        print("===== FINAL SECURITY LOCK =====")
        print("1. Number of letters in the decoded")
        print("   message from Puzzle 1.")
        print("2. Original security code from Puzzle 2.")
        print("3. Number of puzzles before this vault.")
        print("Enter the final four-digit code.")

    def check_answer(self, user_answer):
        if self.is_locked_out():
            return False
        user_answer = str(user_answer.strip())
        if len(user_answer) != 4 or not user_answer.isdigit():
                print("Invalid input. Please enter a four-digit code.")
                self.record_attempt()
                return False
        if self.is_correct_answer(user_answer):
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False
        
